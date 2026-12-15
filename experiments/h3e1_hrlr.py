"""H3-E1: smallest viable HRLR prototype vs matched baselines on the OPS-1 universe.

Usage:
  python experiments/h3e1_hrlr.py probe  CONFIG            # timing / parameter count per arm (no results written)
  python experiments/h3e1_hrlr.py tune   CONFIG            # lr trials per arm on the tuning seed, val only
  python experiments/h3e1_hrlr.py run    CONFIG ARM SEED   # one training run; appends one JSON line per checkpoint
  python experiments/h3e1_hrlr.py analyse CONFIG
Results go to results/<namespace>/; existing files are never overwritten (runs refuse if their key exists).
"""
from __future__ import annotations

import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from axiom.universe import ops as U  # noqa: E402
from axiom.hrlr import models as M  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
VOCAB = U.vocab()
TOK = {t: i for i, t in enumerate(VOCAB)}
OPI = {o: i for i, o in enumerate(U.OPS)}
PAD = TOK["<pad>"]
SPLITS = ("train", "val", "T_iid", "T_enc", "T_comp", "T_len3", "T_xdom")
TESTS = ("T_iid", "T_enc", "T_comp", "T_len3", "T_xdom")


def _ids(toks, L=M.MAXLEN):
    a = [TOK[t] for t in toks][:L]
    return a + [PAD] * (L - len(a))


def tensorize(items):
    full, st, ops, olen, ans, tp, tp_ok = [], [], [], [], [], [], []
    for x in items:
        k = x["tokens"].index("|")
        full.append(_ids(x["tokens"]))
        st.append(_ids(x["tokens"][:k]))
        o = [OPI[c] for c in x["ops"]]
        ops.append(o + [-1] * (3 - len(o)))
        olen.append(len(o))
        a = list(x["answer"]) + [-100] * (M.N_OUT - len(x["answer"]))
        ans.append(a)
        tp.append(_ids(x["tokens_after_first"]) if x["tokens_after_first"] else [PAD] * M.MAXLEN)
        tp_ok.append(bool(x["ops"]) and x["tp_enc"] == x["enc"])
    T = lambda v: torch.tensor(v, dtype=torch.long)  # noqa: E731
    d = {"full": T(full), "st": T(st), "ops": T(ops), "olen": T(olen), "ans": T(ans), "tp": T(tp),
         "tp_ok": torch.tensor(tp_ok, dtype=torch.bool)}
    d["dom"] = np.array([x["domain"] for x in items])
    return d


def take(d, idx):
    return {k: (v[idx] if isinstance(v, torch.Tensor) else v[idx.numpy()]) for k, v in d.items()}


def logits_of(model, b):
    if model.kind == "seq":
        return model.forward_seq(b["full"], b["full"] == PAD)[0]
    W = M.run_iter(model, b["st"], b["st"] == PAD, b["ops"], b["olen"])
    return model.decode(W)


def loss_of(model, b, use_tp, lam):
    lg = logits_of(model, b)
    ce = F.cross_entropy(lg.reshape(-1, M.N_CLS), b["ans"].reshape(-1), ignore_index=-100)
    if not use_tp:
        return ce, ce.detach(), torch.zeros(())
    tpl = M.tp_loss(model, b["st"], b["st"] == PAD, b["ops"], b["olen"], b["tp"], b["tp"] == PAD, b["tp_ok"])
    return ce + lam * tpl, ce.detach(), tpl.detach()


@torch.no_grad()
def exact(model, d, bs=500):
    model.eval()
    ok = []
    for i in range(0, len(d["olen"]), bs):
        b = take(d, torch.arange(i, min(i + bs, len(d["olen"]))))
        pred = logits_of(model, b).argmax(-1)
        m = b["ans"] != -100
        ok.append(((pred == b["ans"]) | ~m).all(1))
    model.train()
    ok = torch.cat(ok).numpy()
    out = {"all": float(ok.mean()), "items": np.packbits(ok).tobytes().hex()}  # A2: per-item correctness
    for dom in U.DOMAINS:
        s = d["dom"] == dom
        if s.any():
            out[dom] = float(ok[s].mean())
    return out


@torch.no_grad()
def val_ce(model, d, bs=500):
    model.eval()
    tot, n = 0.0, 0
    for i in range(0, len(d["olen"]), bs):
        b = take(d, torch.arange(i, min(i + bs, len(d["olen"]))))
        lg = logits_of(model, b)
        m = b["ans"] != -100
        tot += float(F.cross_entropy(lg.reshape(-1, M.N_CLS), b["ans"].reshape(-1), ignore_index=-100, reduction="sum"))
        n += int(m.sum())
    model.train()
    return tot / n


@torch.no_grad()
def retrieval(model, seed):
    """O4 visibility score: does latent(state in e3) retrieve the same state among latent(all states in e1)?
    Uses the half-B states (whose e3 encodings are never trained). Cosine top-1. Chance = 1/|states|."""
    import random
    model.eval()
    rng = random.Random(seed)
    res = {}
    for dom in U.DOMAINS:
        S = U.all_states(dom)
        cand = [U.instance(dom, "e1", s, (), rng) for s in S]
        qs = [i for i, s in enumerate(S) if U.half_of(dom, s) == "B"]
        query = [U.instance(dom, "e3", S[i], (), rng) for i in qs]

        def lat(items, pooled):
            d = tensorize(items)
            if model.kind == "seq":
                return model.latent(d["full"], d["full"] == PAD)
            W = model.encode(d["st"], d["st"] == PAD)
            return W.mean(1) if (pooled and W.dim() == 3) else model.flat(W)
        for pooled in (False, True):
            C = F.normalize(lat(cand, pooled), dim=-1)
            Q = F.normalize(lat(query, pooled), dim=-1)
            top = (Q @ C.T).argmax(-1).numpy()
            res[dom + ("_slotmean" if pooled else "")] = float(np.mean(top == np.array(qs)))
    model.train()
    return res


def git_state():
    c = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = bool(subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT, capture_output=True,
                                text=True).stdout.strip())
    return c, dirty


def load_data(cfg):
    S = U.build_splits(cfg["universe"], cfg["data_seed"])
    return {k: tensorize(v) for k, v in S.items()}


def train(cfg, D, arm, lr, seed, checkpoints, eval_sets, log=None):
    torch.manual_seed(seed)
    torch.set_num_threads(cfg["threads"])
    model = M.build(arm, len(VOCAB), len(U.OPS), cfg["size"])
    use_tp = M.ARMS[arm][1]
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=cfg["wd"])
    g = torch.Generator().manual_seed(seed)
    n = len(D["train"]["olen"])
    out, t0, cpu0 = [], time.time(), time.process_time()
    ce_run = tp_run = 0.0
    for step in range(1, max(checkpoints) + 1):
        for pg in opt.param_groups:
            pg["lr"] = lr * min(1.0, step / cfg["warmup"])
        b = take(D["train"], torch.randint(0, n, (cfg["batch"],), generator=g))
        loss, ce, tpl = loss_of(model, b, use_tp, cfg["tp_weight"])
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        ce_run = 0.98 * ce_run + 0.02 * float(ce)
        tp_run = 0.98 * tp_run + 0.02 * float(tpl)
        if not math.isfinite(float(loss.detach())):
            out.append({"step": step, "diverged": True})
            return out, model
        if step in checkpoints:
            rec = {"step": step, "wall_s": time.time() - t0, "cpu_s": time.process_time() - cpu0,
                   "train_ce_ema": ce_run, "train_tp_ema": tp_run,
                   "acc": {k: exact(model, D[k]) for k in eval_sets}, "val_ce": val_ce(model, D["val"])}
            out.append(rec)
            if log:
                log(rec)
    return out, model


def cmd_probe(cfg):
    D = load_data(cfg)
    for arm in M.ARMS:
        m = M.build(arm, len(VOCAB), len(U.OPS), cfg["size"])
        t = time.time()
        res, _ = train(cfg, D, arm, 1e-3, 0, [cfg["probe_steps"]], ["val"])
        dt = (time.time() - t) / cfg["probe_steps"]
        print(f"{arm:5s} params {M.n_params(m):7d}  {1000 * dt:.1f} ms/step  val {res[-1]['acc']['val']['all']:.3f}")


def cmd_tune(cfg):
    out = ROOT / "results" / cfg["namespace"] / "tune.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out.exists():
        done = {(r["arm"], r["lr"]) for r in map(json.loads, out.read_text().splitlines())}
    D = load_data(cfg)
    commit, dirty = git_state()
    for arm in (sys.argv[3].split(",") if len(sys.argv) > 3 else M.ARMS):
        for lr in cfg["lr_grid"]:
            if (arm, lr) in done:
                continue
            res, _ = train(cfg, D, arm, lr, cfg["tune_seed"], [cfg["tune_steps"]], ["val"])
            with out.open("a") as f:
                f.write(json.dumps({"arm": arm, "lr": lr, "seed": cfg["tune_seed"], "res": res, "commit": commit,
                                    "dirty": dirty}) + "\n")
            print(arm, lr, res[-1].get("acc", {}).get("val"), flush=True)


def chosen_lr(cfg):
    rows = [json.loads(x) for x in (ROOT / "results" / cfg.get("lr_from", cfg["namespace"]) / "tune.jsonl").read_text().splitlines()]
    best = {}
    for r in rows:  # amendment A1: lowest val cross-entropy at the tuning budget; ties -> smaller lr
        v = -r["res"][-1]["val_ce"] if "val_ce" in r["res"][-1] else -float("inf")
        key = (v, -r["lr"])
        if r["arm"] not in best or key > best[r["arm"]][0]:
            best[r["arm"]] = (key, r["lr"])
    return {a: b[1] for a, b in best.items()}


def cmd_run(cfg, arm, seed):
    outdir = ROOT / "results" / cfg["namespace"]
    outdir.mkdir(parents=True, exist_ok=True)  # ceiling runs crashed without this (2026-12-15)
    f = outdir / f"run_{arm}_s{seed}.jsonl"
    if f.exists():
        raise SystemExit(f"refusing to overwrite {f}")
    lr = chosen_lr(cfg)[arm]
    D = load_data(cfg)
    commit, dirty = git_state()
    meta = {"arm": arm, "seed": seed, "lr": lr, "commit": commit, "dirty": dirty, "torch": torch.__version__,
            "device": "cpu", "threads": cfg["threads"]}

    def log(rec):
        with f.open("a") as fh:
            fh.write(json.dumps({**meta, **rec}) + "\n")
    torch.manual_seed(seed)
    init_model = M.build(arm, len(VOCAB), len(U.OPS), cfg["size"])  # same init as train() (same seed, same build)
    meta["retrieval_at_init"] = retrieval(init_model, cfg["data_seed"] + 1)
    res, model = train(cfg, D, arm, lr, seed, cfg["checkpoints"], list(TESTS) + ["val"], log)
    if "diverged" in res[-1]:
        log({"diverged": True})
        return
    mp = outdir / f"model_{arm}_s{seed}.pt"
    torch.save(model.state_dict(), mp)
    import hashlib
    meta["model_sha256"] = hashlib.sha256(mp.read_bytes()).hexdigest()
    with f.open("a") as fh:
        fh.write(json.dumps({**meta, "final": True, "retrieval": retrieval(model, cfg["data_seed"] + 1),
                             "params": M.n_params(model)}) + "\n")
    print(arm, seed, res[-1]["acc"], flush=True)


T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262}


def load_runs(cfg):
    R = {}
    for f in sorted((ROOT / "results" / cfg["namespace"]).glob("run_*.jsonl")):
        rows = [json.loads(x) for x in f.read_text().splitlines()]
        arm, seed = rows[0]["arm"], rows[0]["seed"]
        R[(arm, seed)] = {"ckpt": {r["step"]: r for r in rows if "acc" in r},
                          "final": next((r for r in rows if r.get("final")), None),
                          "diverged": any(r.get("diverged") for r in rows)}
    return R


def perm_of(word):
    g = list(range(5))
    for o in word:
        g = [U.OPS[o][g[i]] for i in range(5)]
    return tuple(g)


def primary_masks(cfg):
    """Amendment A2. For each test split: the PRIMARY subset (items whose composed permutation differs from that of
    every word trained in that domain; T_comp and T_len3 restricted to arr) and trivial-heuristic scores on it."""
    S = U.build_splits(cfg["universe"], cfg["data_seed"])
    held = {"".join(p) for p in cfg["universe"]["held_pairs"]}
    w12 = [w for L in (0, 1, 2) for w in map("".join, U.op_sequences(L)) if w not in held]
    trained = {"arr": {perm_of(w) for w in w12}, "bits": {perm_of(w) for w in w12},
               "graph": {perm_of(w) for L in (0, 1) for w in map("".join, U.op_sequences(L))}}
    look = {U.state_key(d, st): st for d in U.DOMAINS for st in U.all_states(d)}
    out = {}
    for sp in TESTS:
        items = S[sp]
        novel = np.array([perm_of(x["ops"]) not in trained[x["domain"]] for x in items])
        dom = np.array([x["domain"] for x in items])
        if sp in ("T_comp", "T_len3"):
            mask = novel & (dom == "arr")
        elif sp == "T_xdom":
            mask = novel
        else:
            mask = np.ones(len(items), bool)
        heur = {}
        for name, f in {"copy": lambda w: "", "first_op": lambda w: w[:1], "last_op": lambda w: w[-1:]}.items():
            ok = np.array([U.canonical(x["domain"], U.apply_ops(x["domain"], look[x["state"]], f(x["ops"]))) == tuple(x["answer"])
                           for x in items])
            heur[name] = float(ok[mask].mean())
        # heuristic floor only where the heuristics are meaningful (they assume the input is already decoded, which
        # is exactly what T_enc tests, and T_iid is the positive control): T_comp, T_len3, T_xdom
        fl = max(0.10, max(heur.values()) + 0.05) if sp in ("T_comp", "T_len3", "T_xdom") else 0.10
        out[sp] = {"mask": mask, "n": int(mask.sum()), "heuristics": heur, "floor": fl}
    return out


def item_acc(rec_acc, mask):
    bits = np.unpackbits(np.frombuffer(bytes.fromhex(rec_acc["items"]), dtype=np.uint8))[:len(mask)].astype(bool)
    return float(bits[mask].mean())


T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262}


def load_runs(cfg):
    R = {}
    for f in sorted((ROOT / "results" / cfg["namespace"]).glob("run_*.jsonl")):
        rows = [json.loads(x) for x in f.read_text().splitlines()]
        arm, seed = rows[0]["arm"], rows[0]["seed"]
        R[(arm, seed)] = {"ckpt": {r["step"]: r for r in rows if "acc" in r},
                          "final": next((r for r in rows if r.get("final")), None),
                          "diverged": any(r.get("diverged") for r in rows), "init": rows[0].get("retrieval_at_init")}
    return R


def ci_of(d):
    if len(d) < 2:
        return {"n": len(d), "mean": float(np.mean(d)) if d else None, "ci": None, "wins": False}
    m, se = float(np.mean(d)), float(np.std(d, ddof=1) / math.sqrt(len(d)))
    h = T975[len(d) - 1] * se
    return {"n": len(d), "mean": m, "ci": [m - h, m + h], "wins": m - h > 0}


def cmd_analyse(cfg):
    R = load_runs(cfg)
    PM = primary_masks(cfg)
    arms = [a for a in M.ARMS if any(x == a for (x, _) in R)]
    cps = cfg["checkpoints"]
    first, last = min(cps), max(cps)
    seeds_of = lambda a: sorted(s for (x, s) in R if x == a and not R[(x, s)]["diverged"])  # noqa: E731

    def acc_p(a, s, st, sp):  # primary-subset accuracy (A2)
        return item_acc(R[(a, s)]["ckpt"][st]["acc"][sp], PM[sp]["mask"])

    def paired(a, b, sp, st, st_b=None):
        st_b = st if st_b is None else st_b
        ss = [s for s in seeds_of(a) if s in seeds_of(b) and st in R[(a, s)]["ckpt"] and st_b in R[(b, s)]["ckpt"]]
        return ci_of([acc_p(a, s, st, sp) - acc_p(b, s, st_b, sp) for s in ss])

    out = {"primary_subsets": {sp: {k: v for k, v in PM[sp].items() if k != "mask"} for sp in TESTS},
           "table_primary": {}, "table_all": {}, "retrieval": {}, "retrieval_at_init": {}, "cpu_s": {},
           "comparisons": {}, "predictions": {}, "diverged": [f"{a}_s{s}" for (a, s), v in R.items() if v["diverged"]]}
    for a in arms:
        ss = seeds_of(a)
        out["table_primary"][a] = {str(st): {sp: float(np.mean([acc_p(a, s, st, sp) for s in ss])) for sp in TESTS} for st in cps}
        out["table_all"][a] = {str(st): {sp: float(np.mean([R[(a, s)]["ckpt"][st]["acc"][sp]["all"] for s in ss]))
                                         for sp in list(TESTS) + ["val"]} for st in cps}
        fin = [R[(a, s)]["final"] for s in ss if R[(a, s)]["final"]]
        keys = fin[0]["retrieval"].keys() if fin else []
        out["retrieval"][a] = {k: float(np.mean([f["retrieval"][k] for f in fin])) for k in keys}
        ini = [R[(a, s)]["init"] for s in ss if R[(a, s)]["init"]]
        out["retrieval_at_init"][a] = {k: float(np.mean([f[k] for f in ini])) for k in (ini[0].keys() if ini else [])}
        out["cpu_s"][a] = {str(st): float(np.mean([R[(a, s)]["ckpt"][st]["cpu_s"] for s in ss])) for st in cps}
    tab = lambda a, sp, st=last: out["table_primary"][a][str(st)][sp]  # noqa: E731
    out["not_tested"] = [sp for sp in TESTS if all(tab(a, sp) < PM[sp]["floor"] for a in arms)]
    tested = lambda sps: [sp for sp in sps if sp not in out["not_tested"]]  # noqa: E731
    C = out["comparisons"]
    for a, b in [("H", "V"), ("H", "T"), ("H", "H-TP"), ("V", "V-TP"), ("V", "T")]:
        for sp in TESTS:
            C[f"{a}>{b}|{sp}"] = paired(a, b, sp, last)
    for sp in TESTS:  # compute-matched pairs: H costs ~1.8x T and ~1.8x V per step
        C[f"H@10k>T@20k|{sp}"] = paired("H", "T", sp, 10000, 20000)
        C[f"H@10k>V@20k|{sp}"] = paired("H", "V", sp, 10000, 20000)
    ret3 = lambda a, s: float(np.mean([R[(a, s)]["final"]["retrieval"][d] for d in U.DOMAINS]))  # noqa: E731
    P = out["predictions"]
    P["Q1"] = max(tab(a, "T_iid") for a in arms) >= 0.95
    P["Q2"] = all(tab(a, "T_iid") >= 0.90 for a in arms)
    P["Q3"] = tab("T", "T_len3") < 0.5
    P["Q4"] = tab("H", "T_len3") >= 0.8 and tab("V", "T_len3") >= 0.8
    P["Q5"] = C["H>H-TP|T_xdom"]["wins"] if tested(["T_xdom"]) else "NOT TESTED (floor)"
    P["Q6"] = C["V>V-TP|T_xdom"]["wins"] if tested(["T_xdom"]) else "NOT TESTED (floor)"
    t7 = tested(["T_comp", "T_len3", "T_xdom", "T_enc"])
    P["Q7"] = (sum(C[f"H>V|{sp}"]["wins"] for sp in t7) >= 2) if len(t7) >= 2 else "NOT TESTED (fewer than 2 tested splits)"
    P["Q7_compute_matched"] = sum(C[f"H@10k>V@20k|{sp}"]["wins"] for sp in t7) >= 2 if len(t7) >= 2 else "NOT TESTED"
    t8 = tested(["T_comp", "T_len3", "T_xdom"])
    P["Q8"] = (sum(C[f"H>T|{sp}"]["wins"] for sp in t8) >= 2) if len(t8) >= 2 else "NOT TESTED (fewer than 2 tested splits)"
    P["Q9"] = float(np.mean([out["retrieval"]["H"][d] for d in U.DOMAINS])) >= 0.9
    q10 = {}
    for a, b in (("H", "H-TP"), ("V", "V-TP")):
        ss = [s for s in seeds_of(a) if s in seeds_of(b)]
        q10[f"{a}>{b}"] = ci_of([ret3(a, s) - ret3(b, s) for s in ss])
    out["Q10_detail"] = q10
    P["Q10"] = all(v["wins"] for v in q10.values())
    rev = []
    if tested(["T_xdom"]):
        for i, a in enumerate(arms):
            for b2 in arms[i + 1:]:
                f1, l1 = paired(a, b2, "T_xdom", first), paired(a, b2, "T_xdom", last)
                if f1["ci"] and l1["ci"] and ((f1["ci"][0] > 0 and l1["ci"][1] < 0) or (f1["ci"][1] < 0 and l1["ci"][0] > 0)):
                    rev.append(f"{a}/{b2}")
        P["Q11"] = bool(rev)
    else:
        P["Q11"] = "NOT TESTED (floor)"
    out["Q11_reversals"] = rev
    od = ROOT / "results" / cfg["namespace"] / "summary.json"
    if od.exists():
        raise SystemExit(f"refusing to overwrite {od}")
    od.write_text(json.dumps(out, indent=1))
    print("primary subsets:", {sp: (v["n"], round(v["floor"], 3)) for sp, v in out["primary_subsets"].items()})
    for a in arms:
        print(a, {sp: round(tab(a, sp), 3) for sp in TESTS}, "ret", {k: round(v, 2) for k, v in out["retrieval"][a].items()})
    print("not tested:", out["not_tested"])
    print(P)


if __name__ == "__main__":
    cmd, cfgp = sys.argv[1], sys.argv[2]
    cfg = json.loads(Path(cfgp).read_text())
    os.environ.setdefault("OMP_NUM_THREADS", str(cfg["threads"]))
    {"probe": lambda: cmd_probe(cfg), "tune": lambda: cmd_tune(cfg),
     "run": lambda: cmd_run(cfg, sys.argv[3], int(sys.argv[4])), "analyse": lambda: cmd_analyse(cfg)}[cmd]()

