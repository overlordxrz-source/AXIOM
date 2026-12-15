"""H2-E1 v2: structural pruning, growth and reuse by transfer utility (H2-R), on the H3-E1 V-TP substrate with
module-structured encoder FF units (axiom/h2/modvec.py). Preregistration: research/preregistrations/H2E1.md.

  python experiments/h2e1_modvec.py probe   CONFIG ARMS     # timing + val/train accuracy only; writes nothing
  python experiments/h2e1_modvec.py tune    CONFIG [ARMS]   # lr trials on the tuning seed, val CE -> results/<ns>/tune.jsonl
  python experiments/h2e1_modvec.py run     CONFIG ARM SEED # -> results/<ns>/run_<arm>_s<seed>.jsonl (refuses to overwrite)
  python experiments/h2e1_modvec.py analyse CONFIG          # -> results/<ns>/summary.json (refuses to overwrite)
"""
from __future__ import annotations

import importlib.util
import copy
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location("h3", ROOT / "experiments" / "h3e1_hrlr.py")
H3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H3)
from axiom.h2 import modvec as MV  # noqa: E402
from axiom.universe import ops as U  # noqa: E402

TESTS = ("T_iid", "T_enc", "T_comp", "T_len3", "T_xdom")
PAD = H3.PAD
SPARSE = ("B1", "B2", "B3")


def load(cfg):
    S = U.build_splits(cfg["universe"], cfg["data_seed"])
    return {k: H3.tensorize(v) for k, v in S.items()}


def cat(a, b):
    return {k: (torch.cat([a[k], b[k]]) if isinstance(a[k], torch.Tensor) else np.concatenate([a[k], b[k]])) for k in a}


@torch.no_grad()
def ce_on(model, b):
    model.eval()
    lg = H3.logits_of(model, b)
    model.train()
    return float(F.cross_entropy(lg.reshape(-1, H3.M.N_CLS), b["ans"].reshape(-1), ignore_index=-100))


def mv_batch(D, cfg):
    """Finding 1: a FIXED, domain-STRATIFIED meta-validation batch (about n/3 per domain, rng seed 0)."""
    rng = np.random.default_rng(0)
    k = cfg["mv_batch"] // len(U.DOMAINS)
    idx = np.concatenate([rng.choice(np.where(D["metaval"]["dom"] == d)[0], k, replace=False) for d in U.DOMAINS])
    return H3.take(D["metaval"], torch.tensor(np.sort(idx)))


def train(cfg, D, arm, lr, seed, checkpoints, eval_sets, log=None):
    torch.manual_seed(seed)
    torch.set_num_threads(cfg["threads"])
    g = torch.Generator().manual_seed(seed + 7)
    model = MV.build(arm, len(H3.VOCAB), len(U.OPS), cfg["size"])
    tr = cat(D["train"], D["metaval"]) if arm == "B0mv" else D["train"]
    if arm in ("B2", "B3"):
        MV.init_sparse(model, 0.5, g)
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=cfg["wd"])
    n, last, P = len(tr["olen"]), max(checkpoints), cfg["topo_every"]
    topo_end = cfg["topo_until_step"]  # finding 5: absolute, identical in tuning and confirmatory runs
    mvb = mv_batch(D, cfg)
    consolidated, events, out = [], {"regrown": 0, "scorings": 0, "regrown_mods": [], "min_utility": []}, []
    cpu0, ce_ema = time.process_time(), 0.0
    for step in range(1, last + 1):
        for pg in opt.param_groups:
            pg["lr"] = lr * min(1.0, step / cfg["warmup"])
        b = H3.take(tr, torch.randint(0, n, (cfg["batch"],), generator=g))
        lg = H3.logits_of(model, b)
        loss = F.cross_entropy(lg.reshape(-1, H3.M.N_CLS), b["ans"].reshape(-1), ignore_index=-100)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        snaps = MV.snapshot(model, consolidated) if consolidated else None
        opt.step()
        if snaps:  # finding 2: B5 reuse = consolidated modules move at factor x the normal update
            MV.blend_update(snaps, cfg["consolidate_factor"])
        lv = float(loss.detach())
        ce_ema = 0.98 * ce_ema + 0.02 * lv
        if not math.isfinite(lv):
            out.append({"step": step, "diverged": True})
            return out, model
        with torch.no_grad():  # keep pruned weights exactly zero (masks also gate the forward pass)
            for W, m in model.masked():
                W.mul_(m)
        if step in checkpoints:  # finding 4: evaluate BEFORE any topology update at this step
            rec = {"step": step, "cpu_s": time.process_time() - cpu0, "train_ce_ema": ce_ema,
                   "val_ce": H3.val_ce(model, D["val"]), "nonzero": model.nonzero(),
                   "events": {**copy.deepcopy(events), "consolidated": [list(c) for c in consolidated]},  # N8
                   "acc": {k: H3.exact(model, D[k]) for k in eval_sets}}
            out.append(rec)
            if log:
                log(rec)
        if arm == "B1" and 500 <= step <= 1500 and step % 100 == 0:
            MV.magnitude_prune(model, 0.5 * (1 - (1 - (step - 500) / 1000) ** 3))
        topo_ok = step >= 500 and step % P == 0 and step <= topo_end
        if arm in ("B2", "B3") and topo_ok:
            MV.prune_regrow(model, 0.1, g, by_magnitude=(arm == "B3"), opt=opt)  # finding 11: moments zeroed at grown weights
        if arm == "B5" and topo_ok:
            Um = MV.module_utility(model, lambda mm: ce_on(mm, mvb))
            events["scorings"] += 1
            lo = min(Um, key=Um.get)
            events["min_utility"].append(round(Um[lo], 5))
            if Um[lo] < cfg["tau"]:
                MV.regrow_module(model, lo, g)
                MV.reset_module_moments(opt, model, lo)  # finding 3: only the regrown module's moments
                events["regrown"] += 1
                events["regrown_mods"].append(list(lo))
            consolidated = sorted(Um, key=Um.get)[-cfg["n_consolidate"]:]
    model.consolidated = consolidated
    return out, model


@torch.no_grad()
def mechanism(model, D, rng, cfg):
    """H2-M: ablate the 2 modules with the highest metaval utility vs 10 random 2-module ablations; drop in T_enc."""
    mvb = mv_batch(D, cfg)
    Um = MV.module_utility(model, lambda mm: ce_on(mm, mvb))
    mods = model.mod_list()
    base = H3.exact(model, D["T_enc"])["all"]

    def drop(sel):
        model.set_off(sel)
        a = H3.exact(model, D["T_enc"])["all"]
        model.set_off([])
        return base - a
    top = sorted(Um, key=Um.get)[-2:]
    # finding 8: B5's "marked reusable" modules = its last consolidated set; B0 (no rule) uses the top-2 by utility
    marked = [tuple(c) for c in getattr(model, "consolidated", [])] or top
    rand = [drop([mods[i] for i in rng.choice(len(mods), 2, replace=False)]) for _ in range(10)]
    return {"utility": {f"{i}.{k}": v for (i, k), v in Um.items()}, "top2": [list(t) for t in top],
            "marked": [list(t) for t in marked], "drop_marked": drop(marked), "drop_top": drop(top),
            "drop_random": rand, "drop_random_mean": float(np.mean(rand)), "base_T_enc": base}


def cmd_probe(cfg, arms):
    D = load(cfg)
    D["trainsub"] = H3.take(D["train"], torch.arange(3000))
    for arm in arms:
        t = time.time()
        res, m = train(cfg, D, arm, cfg["probe_lr"], 0, cfg["probe_checkpoints"], ["val", "trainsub"])
        print(arm, f"nonzero {m.nonzero()} {1000 * (time.time() - t) / max(cfg['probe_checkpoints']):.1f} ms/step",
              [(r["step"], {k: round(v["all"], 3) for k, v in r["acc"].items()}, r["events"]["regrown"]) for r in res], flush=True)


def cmd_tune(cfg, arms):
    out = ROOT / "results" / cfg["namespace"] / "tune.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    done = {(r["arm"], r["lr"]) for r in map(json.loads, out.read_text().splitlines())} if out.exists() else set()
    D = load(cfg)
    commit, dirty = H3.git_state()
    for arm in arms:
        for lr in cfg["lr_grid"]:
            if (arm, lr) in done:
                continue
            res, _ = train(cfg, D, arm, lr, cfg["tune_seed"], [cfg["tune_steps"]], ["val"])
            with out.open("a") as f:
                f.write(json.dumps({"arm": arm, "lr": lr, "res": res, "commit": commit, "dirty": dirty}) + "\n")
            print(arm, lr, res[-1].get("val_ce"), flush=True)


def cmd_run(cfg, arm, seed):
    od = ROOT / "results" / cfg["namespace"]
    od.mkdir(parents=True, exist_ok=True)
    f = od / f"run_{arm}_s{seed}.jsonl"
    if f.exists():
        raise SystemExit(f"refusing to overwrite {f}")
    lr = H3.chosen_lr(cfg)[arm]
    D = load(cfg)
    commit, dirty = H3.git_state()
    meta = {"arm": arm, "seed": seed, "lr": lr, "commit": commit, "dirty": dirty, "torch": torch.__version__}

    def log(rec):
        with f.open("a") as fh:
            fh.write(json.dumps({**meta, **rec}) + "\n")
    res, model = train(cfg, D, arm, lr, seed, cfg["checkpoints"], list(TESTS) + ["val", "metaval"], log)
    if "diverged" in res[-1]:
        log({"diverged": True})
        return
    mech = mechanism(model, D, np.random.default_rng(seed), cfg) if arm in ("B5", "B0") else None
    log({"final": True, "mechanism": mech})
    print(arm, seed, {k: round(v["all"], 3) for k, v in res[-1]["acc"].items()}, flush=True)


def ci(d):
    if len(d) < 2:  # N9: loud but non-crashing
        return {"n": len(d), "mean": float(np.mean(d)) if d else float("nan"), "ci": [float("nan"), float("nan")]}
    m = float(np.mean(d))
    h = H3.T975[len(d) - 1] * float(np.std(d, ddof=1)) / math.sqrt(len(d))
    return {"n": len(d), "mean": m, "ci": [m - h, m + h]}


def cmd_analyse(cfg):
    R = {}
    for f in sorted((ROOT / "results" / cfg["namespace"]).glob("run_*.jsonl")):
        rows = [json.loads(x) for x in f.read_text().splitlines()]
        R[(rows[0]["arm"], rows[0]["seed"])] = {"ckpt": {r["step"]: r for r in rows if "acc" in r},
                                                "final": next((r for r in rows if r.get("final")), None),
                                                "diverged": any(r.get("diverged") for r in rows)}
    PM = H3.primary_masks(cfg)

    def A(a, s, st, sp):
        return H3.item_acc(R[(a, s)]["ckpt"][st]["acc"][sp], PM[sp]["mask"]) if sp in PM else R[(a, s)]["ckpt"][st]["acc"][sp]["all"]
    arms, cps, last = list(MV.ARMS), cfg["checkpoints"], max(cfg["checkpoints"])
    ok = lambda a: sorted(s for (x, s) in R if x == a and not R[(x, s)]["diverged"])  # noqa: E731
    out = {"table": {}, "gap": {}, "verdict": {}, "mechanism": {}, "cpu_s": {}, "nonzero": {}, "predictions": {},
           "diverged": [f"{a}_s{s}" for (a, s), v in R.items() if v["diverged"]]}
    for a in arms:
        out["table"][a] = {str(st): {sp: float(np.mean([A(a, s, st, sp) for s in ok(a)])) for sp in list(TESTS) + ["metaval"]} for st in cps}
        out["cpu_s"][a] = float(np.mean([R[(a, s)]["ckpt"][last]["cpu_s"] for s in ok(a)]))
        out["nonzero"][a] = R[(a, ok(a)[0])]["ckpt"][last]["nonzero"] if ok(a) else None  # N9
    base = ["B0", "B0L", "B1", "B2", "B3"]
    for sp in ("T_enc", "T_comp"):
        for st in cps:
            best = max(base, key=lambda a: out["table"][a][str(st)][sp])
            ss = [s for s in ok("B5") if s in ok(best)]
            out["gap"][f"{sp}@{st}"] = {"best_baseline": best, **ci([A("B5", s, st, sp) - A(best, s, st, sp) for s in ss])}
            ss = [s for s in ok("B5") if s in ok("B0mv")]
            out["gap"][f"{sp}@{st}|vs_B0mv"] = ci([A("B5", s, st, sp) - A("B0mv", s, st, sp) for s in ss])
    for st in cps:  # finding 6: selection-free comparator for CONTRADICTED
        ss = [s for s in ok("B5") if s in ok("B0")]
        out["gap"][f"T_enc@{st}|vs_B0"] = ci([A("B5", s, st, "T_enc") - A("B0", s, st, "T_enc") for s in ss])
    out["T_enc_by_domain"] = {a: {str(st): {d: float(np.mean([R[(a, s)]["ckpt"][st]["acc"]["T_enc"].get(d, float("nan")) for s in ok(a)]))
                                            for d in U.DOMAINS} for st in cps} for a in arms}
    d = cfg["min_effect"]
    g = [out["gap"][f"T_enc@{st}"] for st in cps]
    g0 = [out["gap"][f"T_enc@{st}|vs_B0"] for st in cps]
    p1 = out["table"]["B0"][str(last)]["T_iid"] >= 0.90
    if not p1:  # finding 10: the P1 stop rule is enforced
        v = "NOT COMPARED (P1 failed: B0 < 0.90 on T_iid at the final budget)"
    elif all(out["table"][a][str(last)]["T_enc"] < 0.10 for a in arms):
        v = "NOT TESTED (T_enc at floor for every arm)"
    elif sum(x["ci"][0] > 0 and x["mean"] >= d for x in g) >= 2:
        v = "SUPPORTED"
    elif all(x["ci"][1] < d for x in g) and all(x["ci"][1] < d for x in g0) and all(x["mean"] <= 0 for x in g0):
        v = "CONTRADICTED"
    else:
        v = "INCONCLUSIVE"
    out["verdict"]["H2-R"] = v
    out["verdict"]["scope"] = "the fixed rule tau=0.001, P=250, top-2 consolidation at 0.1x update (finding 7)"
    mv = out["gap"][f"T_enc@{last}|vs_B0mv"]
    S = [st for st, x in zip(cps, g) if x["ci"][0] > 0 and x["mean"] >= d]  # N1: the budgets that carried SUPPORTED
    out["verdict"]["attributed_to_data"] = v == "SUPPORTED" and sum(out["gap"][f"T_enc@{st}|vs_B0mv"]["ci"][0] > 0 for st in S) < 2
    mech = {}
    for a, key in (("B5", "drop_marked"), ("B0", "drop_top")):
        mech[a] = {s: R[(a, s)]["final"]["mechanism"] for s in ok(a) if R[(a, s)]["final"]}
        out["mechanism"][a] = ci([m[key] - m["drop_random_mean"] for m in mech[a].values()])
    ss = [s for s in mech["B5"] if s in mech["B0"]]
    hm = ci([(mech["B5"][s]["drop_marked"] - mech["B5"][s]["drop_random_mean"]) - (mech["B0"][s]["drop_top"] - mech["B0"][s]["drop_random_mean"]) for s in ss])
    out["mechanism"]["H2-M_B5_minus_B0"] = hm  # finding 8: the discriminating test
    b5 = out["mechanism"]["B5"]  # N4: four outcomes
    if hm["ci"][0] > 0:
        h2m = "PASS"
    elif hm["ci"][1] < 0:
        h2m = "REVERSED (B5 - B0 CI below 0)"
    elif b5["ci"][0] > 0:
        h2m = "NOT RULE-SPECIFIC (B5 targeted > random, but B5 - B0 CI includes 0)"
    else:
        h2m = "FALSIFIED WITHIN SCOPE (B5 targeted vs random CI includes 0)"
    out["verdict"]["H2-M"] = h2m if p1 else "NOT COMPARED (P1 failed)"  # N7
    out["regrowth"] = {s: R[("B5", s)]["ckpt"][last]["events"]["regrown"] for s in ok("B5")}
    hist = {}
    for s_ in ok("B5"):
        for mod in R[("B5", s_)]["ckpt"][last]["events"]["regrown_mods"]:
            hist[f"{mod[0]}.{mod[1]}"] = hist.get(f"{mod[0]}.{mod[1]}", 0) + 1
    out["regrowth_histogram"] = dict(sorted(hist.items()))  # finding 7
    T, G, Mh = out["table"], out["gap"], out["mechanism"]
    P = out["predictions"]
    P["P1"] = p1
    P["P2"] = max(T[a][str(last)]["T_enc"] for a in arms) >= 0.10
    P["P3"] = v == "SUPPORTED"
    P["P4"] = v == "CONTRADICTED"
    P["P9"] = v == "INCONCLUSIVE"
    P["P5"] = G[f"T_enc@{last}|vs_B0mv"]["mean"] > 0
    P["P6"] = Mh["B5"]["ci"][0] > 0
    P["P7"] = Mh["B0"]["ci"][0] > 0
    P["P8"] = T["B0L"][str(last)]["T_enc"] >= T["B0"][str(last)]["T_enc"]
    P["P10"] = out["verdict"]["H2-M"] == "PASS"
    if not p1:  # N7: comparative predictions are not scored when P1 fails
        for k in ("P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10"):
            P[k] = "NOT COMPARED"
    p = ROOT / "results" / cfg["namespace"] / "summary.json"
    if p.exists():
        raise SystemExit(f"refusing to overwrite {p}")
    p.write_text(json.dumps(out, indent=1))
    for a in arms:
        print(a, {sp: round(x, 3) for sp, x in T[a][str(last)].items()}, "cpu", round(out["cpu_s"][a]), "nz", out["nonzero"][a])
    print(json.dumps({k: out[k] for k in ("gap", "verdict", "mechanism", "predictions", "diverged", "regrowth")}, indent=1))


if __name__ == "__main__":
    cmd, cfg = sys.argv[1], json.loads(Path(sys.argv[2]).read_text())
    arms = sys.argv[3].split(",") if len(sys.argv) > 3 and cmd in ("probe", "tune") else list(MV.ARMS)
    {"probe": lambda: cmd_probe(cfg, arms), "tune": lambda: cmd_tune(cfg, arms),
     "run": lambda: cmd_run(cfg, sys.argv[3], int(sys.argv[4])), "analyse": lambda: cmd_analyse(cfg)}[cmd]()
