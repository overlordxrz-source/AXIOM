"""H2-E1: structural pruning, growth and reuse (H2-R) on OPS-1 with a meta-validation reserve.

  python experiments/h2e1_structure.py probe   CONFIG [ARMS]   # timing + accuracy, no results written
  python experiments/h2e1_structure.py tune    CONFIG [ARMS]   # lr trials on the tuning seed, val CE
  python experiments/h2e1_structure.py run     CONFIG ARM SEED
  python experiments/h2e1_structure.py analyse CONFIG
"""
from __future__ import annotations

import importlib.util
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
from axiom.h2 import modular as MM  # noqa: E402
from axiom.universe import ops as U  # noqa: E402

TESTS = ("T_iid", "T_enc", "T_comp", "T_len3", "T_xdom")
PAD = H3.PAD


def load(cfg):
    S = U.build_splits(cfg["universe"], cfg["data_seed"])
    D = {k: H3.tensorize(v) for k, v in S.items()}
    return D


def cat(a, b):
    return {k: (torch.cat([a[k], b[k]]) if isinstance(a[k], torch.Tensor) else np.concatenate([a[k], b[k]])) for k in a}


@torch.no_grad()
def acc(model, d, bs=1000, mod_off=None):
    model.eval()
    ok = []
    for i in range(0, len(d["olen"]), bs):
        ids, ans = d["full"][i:i + bs], d["ans"][i:i + bs]
        p = model(ids, mod_off).argmax(-1)
        ok.append(((p == ans) | (ans == -100)).all(1))
    model.train()
    ok = torch.cat(ok).numpy()
    out = {"all": float(ok.mean()), "items": np.packbits(ok).tobytes().hex()}
    for dom in U.DOMAINS:
        s = d["dom"] == dom
        if s.any():
            out[dom] = float(ok[s].mean())
    return out


@torch.no_grad()
def ce(model, d):
    model.eval()
    lg = model(d["full"])
    model.train()
    return float(F.cross_entropy(lg.reshape(-1, MM.N_CLS), d["ans"].reshape(-1), ignore_index=-100))


def train(cfg, D, arm, lr, seed, checkpoints, eval_sets, log=None):
    torch.manual_seed(seed)
    torch.set_num_threads(cfg["threads"])
    g = torch.Generator().manual_seed(seed + 7)
    model = MM.build(arm, len(H3.VOCAB))
    tr = cat(D["train"], D["metaval"]) if arm == "B0mv" else D["train"]
    if arm in ("B2", "B3"):
        MM.init_sparse(model, 0.5, g)
    groups = [{"params": [p for n, p in model.named_parameters()], "lr": lr}]
    opt = torch.optim.AdamW(groups, lr=lr, weight_decay=cfg["wd"])
    n = len(tr["olen"])
    P, last = cfg["topo_every"], max(checkpoints)
    mv = D["metaval"]
    mv_idx = torch.arange(min(cfg["mv_batch"], len(mv["olen"])))
    consolidated, events, out = [], {"regrown": 0, "scorings": 0}, []
    cpu0, ce_ema = time.process_time(), 0.0
    for step in range(1, last + 1):
        lr_now = lr * min(1.0, step / cfg["warmup"])
        for pg in opt.param_groups:
            pg["lr"] = lr_now
        b = torch.randint(0, n, (cfg["batch"],), generator=g)
        lg = model(tr["full"][b])
        loss = F.cross_entropy(lg.reshape(-1, MM.N_CLS), tr["ans"][b].reshape(-1), ignore_index=-100)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        if consolidated:  # B5 reuse: consolidated modules learn at 0.1x (scale their W1 rows / W2 columns grads)
            w = model.Hd // model.M
            for m in consolidated:
                sl = slice(m * w, (m + 1) * w)
                model.W1.weight.grad[sl] *= 0.1
                model.W1.bias.grad[sl] *= 0.1
                model.W2.weight.grad[:, sl] *= 0.1
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        ce_ema = 0.98 * ce_ema + 0.02 * float(loss.detach())
        if not math.isfinite(float(loss.detach())):
            out.append({"step": step, "diverged": True})
            return out, model
        # topology rules
        if arm == "B1" and 500 <= step <= 1500 and step % 100 == 0:
            MM.magnitude_prune(model, 0.5 * (1 - (1 - (step - 500) / 1000) ** 3))
        if arm in ("B2", "B3") and step >= 500 and step % P == 0 and step <= cfg["topo_until"] * last:
            MM.prune_regrow(model, 0.1, g, by_magnitude=(arm == "B3"))
        if arm == "B5" and step >= 500 and step % P == 0 and step <= cfg["topo_until"] * last:
            U_m = MM.module_utility(model, mv["full"][mv_idx], mv["ans"][mv_idx])
            events["scorings"] += 1
            lo = int(np.argmin(U_m))
            if U_m[lo] < cfg["tau"]:
                MM.regrow_module(model, lo, g)
                for st in opt.state.values():  # reset Adam moments (all; cheap and conservative)
                    st.clear()
                events["regrown"] += 1
            consolidated = [int(i) for i in np.argsort(U_m)[-2:]]
        if step in checkpoints:
            rec = {"step": step, "cpu_s": time.process_time() - cpu0, "train_ce_ema": ce_ema, "val_ce": ce(model, D["val"]),
                   "nonzero": model.nonzero(), "events": dict(events),
                   "acc": {k: acc(model, D[k]) for k in eval_sets}}
            out.append(rec)
            if log:
                log(rec)
    return out, model


@torch.no_grad()
def mechanism(model, D, rng, k=2, n_random=10):
    """H2-M: ablate the top-k modules by meta-validation utility vs k random modules; drop in T_enc accuracy."""
    mv = D["metaval"]
    U_m = MM.module_utility(model, mv["full"], mv["ans"])
    base = acc(model, D["T_enc"])["all"]
    top = [int(i) for i in np.argsort(U_m)[-k:]]
    d_top = base - acc(model, D["T_enc"], mod_off=top)["all"]
    d_rand = [base - acc(model, D["T_enc"], mod_off=list(rng.choice(model.M, k, replace=False)))["all"] for _ in range(n_random)]
    return {"utility": U_m, "top": top, "drop_top": d_top, "drop_random_mean": float(np.mean(d_rand)), "base_T_enc": base}


def cmd_probe(cfg, arms):
    D = load(cfg)
    for arm in arms:
        t = time.time()
        res, m = train(cfg, D, arm, 1e-3, 0, [cfg["probe_steps"]], list(TESTS) + ["metaval"])
        r = res[-1]
        print(arm, f"nonzero {m.nonzero()} {1000 * (time.time() - t) / cfg['probe_steps']:.1f} ms/step",
              {k: round(v["all"], 3) for k, v in r["acc"].items()}, r["events"], flush=True)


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
    mech = mechanism(model, D, np.random.default_rng(seed)) if arm in ("B5", "B0") else None
    with f.open("a") as fh:
        fh.write(json.dumps({**meta, "final": True, "mechanism": mech}) + "\n")
    print(arm, seed, {k: round(v["all"], 3) for k, v in res[-1]["acc"].items()}, flush=True)


def cmd_analyse(cfg):
    R = {}
    for f in sorted((ROOT / "results" / cfg["namespace"]).glob("run_*.jsonl")):
        rows = [json.loads(x) for x in f.read_text().splitlines()]
        R[(rows[0]["arm"], rows[0]["seed"])] = {"ckpt": {r["step"]: r for r in rows if "acc" in r},
                                                "final": next((r for r in rows if r.get("final")), None)}
    arms = list(MM.ARMS)
    PM = H3.primary_masks(cfg)  # shortcut-free primary subsets, as in H3-E1 A2 (T_enc: all items)

    def A(a, s, st, sp):
        r = R[(a, s)]["ckpt"][st]["acc"][sp]
        return H3.item_acc(r, PM[sp]["mask"]) if sp in PM else r["all"]
    seeds = sorted({s for (_, s) in R})
    out = {"table": {}, "gap": {}, "verdict": {}, "mechanism": {}, "cpu_s": {}, "nonzero": {}}
    for a in arms:
        ss = [s for s in seeds if (a, s) in R]
        out["table"][a] = {str(st): {sp: float(np.mean([A(a, s, st, sp) for s in ss])) for sp in list(TESTS) + ["metaval"]}
                           for st in cfg["checkpoints"]}
        out["cpu_s"][a] = float(np.mean([R[(a, s)]["ckpt"][max(cfg["checkpoints"])]["cpu_s"] for s in ss]))
        out["nonzero"][a] = R[(a, ss[0])]["ckpt"][max(cfg["checkpoints"])]["nonzero"]
    base_arms = ["B0", "B0L", "B1", "B2", "B3"]
    for sp in ("T_enc", "T_comp"):
        for st in cfg["checkpoints"]:
            best = max(base_arms, key=lambda a: out["table"][a][str(st)][sp])  # best baseline chosen by mean (favours baselines)
            d = [A("B5", s, st, sp) - A(best, s, st, sp) for s in seeds if ("B5", s) in R and (best, s) in R]
            m, se = float(np.mean(d)), float(np.std(d, ddof=1) / math.sqrt(len(d)))
            h = H3.T975[len(d) - 1] * se
            out["gap"][f"{sp}@{st}"] = {"best_baseline": best, "mean": m, "ci": [m - h, m + h]}
            dmv = [A("B5", s, st, sp) - A("B0mv", s, st, sp) for s in seeds if ("B0mv", s) in R]
            out["gap"][f"{sp}@{st}|vs_B0mv"] = {"mean": float(np.mean(dmv))}
    delta = cfg["min_effect"]
    g = [out["gap"][f"T_enc@{st}"] for st in cfg["checkpoints"]]
    if sum(x["ci"][0] > 0 for x in g) >= 2:
        out["verdict"]["H2-R"] = "SUPPORTED (B5 > best baseline on T_enc, CI > 0, at >= 2 of 3 budgets)"
    elif all(x["ci"][1] < delta for x in g):
        out["verdict"]["H2-R"] = f"CONTRADICTED (upper CI < min effect {delta} at every budget)"
    else:
        out["verdict"]["H2-R"] = "INCONCLUSIVE"
    for a in ("B5", "B0"):
        ms = [R[(a, s)]["final"]["mechanism"] for s in seeds if (a, s) in R and R[(a, s)]["final"]]
        d = [m["drop_top"] - m["drop_random_mean"] for m in ms]
        mu, se = float(np.mean(d)), float(np.std(d, ddof=1) / math.sqrt(len(d)))
        out["mechanism"][a] = {"targeted_minus_random": mu, "ci": [mu - H3.T975[len(d) - 1] * se, mu + H3.T975[len(d) - 1] * se]}
    out["primary_subsets"] = {sp: {k: v for k, v in PM[sp].items() if k != "mask"} for sp in PM}
    out["not_tested"] = [sp for sp in ("T_enc", "T_comp") if all(out["table"][a][str(max(cfg["checkpoints"]))][sp] < PM[sp]["floor"] for a in arms)]
    if "T_enc" in out["not_tested"]:
        out["verdict"]["H2-R"] = "NOT TESTED (T_enc at floor for every arm)"
    p = ROOT / "results" / cfg["namespace"] / "summary.json"
    if p.exists():
        raise SystemExit(f"refusing to overwrite {p}")
    p.write_text(json.dumps(out, indent=1))
    for a in arms:
        print(a, {sp: round(v, 3) for sp, v in out["table"][a][str(max(cfg["checkpoints"]))].items()}, "cpu", round(out["cpu_s"][a]), "nz", out["nonzero"][a])
    print(json.dumps({k: out[k] for k in ("gap", "verdict", "mechanism")}, indent=1))


if __name__ == "__main__":
    cmd, cfg = sys.argv[1], json.loads(Path(sys.argv[2]).read_text())
    arms = sys.argv[3].split(",") if len(sys.argv) > 3 and cmd in ("probe", "tune") else list(MM.ARMS)
    {"probe": lambda: cmd_probe(cfg, arms), "tune": lambda: cmd_tune(cfg, arms),
     "run": lambda: cmd_run(cfg, sys.argv[3], int(sys.argv[4])), "analyse": lambda: cmd_analyse(cfg)}[cmd]()
