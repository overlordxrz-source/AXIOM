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
    full, st, ops, olen, ans, tp = [], [], [], [], [], []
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
    T = lambda v: torch.tensor(v, dtype=torch.long)  # noqa: E731
    d = {"full": T(full), "st": T(st), "ops": T(ops), "olen": T(olen), "ans": T(ans), "tp": T(tp)}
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
    tpl = M.tp_loss(model, b["st"], b["st"] == PAD, b["ops"], b["olen"], b["tp"], b["tp"] == PAD)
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
    out = {"all": float(ok.mean())}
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

        def lat(items):
            d = tensorize(items)
            if model.kind == "seq":
                return model.latent(d["full"], d["full"] == PAD)
            return model.flat(model.encode(d["st"], d["st"] == PAD))
        C = F.normalize(lat(cand), dim=-1)
        Q = F.normalize(lat(query), dim=-1)
        top = (Q @ C.T).argmax(-1).numpy()
        res[dom] = float(np.mean(top == np.array(qs)))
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


def paired(R, a, b, split, step, step_b=None):
    step_b = step if step_b is None else step_b
    seeds = sorted(s for (x, s) in R if x == a and (b, s) in R and step in R[(a, s)]["ckpt"] and step_b in R[(b, s)]["ckpt"])
    d = [R[(a, s)]["ckpt"][step]["acc"][split]["all"] - R[(b, s)]["ckpt"][step_b]["acc"][split]["all"] for s in seeds]
    if len(d) < 2:
        return {"n": len(d), "mean": float(np.mean(d)) if d else None, "ci": None, "wins": False}
    m, se = float(np.mean(d)), float(np.std(d, ddof=1) / math.sqrt(len(d)))
    h = T975[len(d) - 1] * se
    return {"n": len(d), "mean": m, "ci": [m - h, m + h], "wins": m - h > 0}


def cmd_analyse(cfg):
    R = load_runs(cfg)
    arms = list(M.ARMS)
    last, first = max(cfg["checkpoints"]), min(cfg["checkpoints"])
    out = {"table": {}, "retrieval": {}, "cpu_s": {}, "comparisons": {}, "predictions": {}}
    for a in arms:
        seeds = sorted(s for (x, s) in R if x == a)
        out["table"][a] = {str(step): {sp: (float(np.mean([R[(a, s)]["ckpt"][step]["acc"][sp]["all"] for s in seeds
                                                           if step in R[(a, s)]["ckpt"]])) if seeds else None)
                                       for sp in list(TESTS) + ["val"]} for step in cfg["checkpoints"]}
        fin = [R[(a, s)]["final"] for s in seeds if R[(a, s)]["final"]]
        out["retrieval"][a] = {d: float(np.mean([f["retrieval"][d] for f in fin])) for d in U.DOMAINS} if fin else None
        out["cpu_s"][a] = float(np.mean([R[(a, s)]["ckpt"][last]["cpu_s"] for s in seeds if last in R[(a, s)]["ckpt"]])) if seeds else None
        out["diverged"] = {f"{x}_s{s}": True for (x, s), v in R.items() if v["diverged"]}
    for a, b in [("H", "V"), ("H", "T"), ("H", "H-TP"), ("V", "V-TP"), ("V", "T")]:
        for sp in TESTS:
            out["comparisons"][f"{a}>{b}|{sp}"] = paired(R, a, b, sp, last)
    for sp in TESTS:  # A1: compute-matched pair (H costs ~1.8x T per step): H at 10k vs T at 20k
        out["comparisons"][f"H@10k>T@20k|{sp}"] = paired(R, "H", "T", sp, 10000, 20000)
    tab = lambda a, sp, st=last: out["table"][a][str(st)][sp]  # noqa: E731
    # A1 floor rule: a split where every arm is below 0.10 at the final checkpoint is "not tested"
    out["not_tested"] = [sp for sp in TESTS if all(tab(a, sp) < 0.10 for a in arms)]
    C = out["comparisons"]
    mret = {a: (float(np.mean(list(v.values()))) if v else None) for a, v in out["retrieval"].items()}
    P = out["predictions"]
    P["Q1"] = max(tab(a, "T_iid") for a in arms) >= 0.95
    P["Q2"] = all(tab(a, "T_iid") >= 0.90 for a in arms)
    P["Q3"] = tab("T", "T_len3") < 0.5
    P["Q4"] = tab("H", "T_len3") >= 0.8 and tab("V", "T_len3") >= 0.8
    P["Q5"] = C["H>H-TP|T_xdom"]["wins"]
    P["Q6"] = C["V>V-TP|T_xdom"]["wins"]
    P["Q7"] = sum(C[f"H>V|{sp}"]["wins"] for sp in ("T_comp", "T_len3", "T_xdom", "T_enc")) >= 2
    P["Q8"] = sum(C[f"H>T|{sp}"]["wins"] for sp in ("T_comp", "T_len3", "T_xdom")) >= 2
    P["Q9"] = mret["H"] >= 0.9
    P["Q10"] = mret["H"] > mret["H-TP"] and mret["V"] > mret["V-TP"]
    # A1: Q11 = some pair of arms reverses on T_xdom between the first and last checkpoint, both paired CIs excluding 0
    rev = []
    for i, a in enumerate(arms):
        for b2 in arms[i + 1:]:
            f1, l1 = paired(R, a, b2, "T_xdom", first), paired(R, a, b2, "T_xdom", last)
            if f1["ci"] and l1["ci"] and ((f1["ci"][0] > 0 and l1["ci"][1] < 0) or (f1["ci"][1] < 0 and l1["ci"][0] > 0)):
                rev.append(f"{a}/{b2}")
    P["Q11"] = bool(rev)
    out["Q11_reversals"] = rev
    for q, sps in {"Q5": ["T_xdom"], "Q6": ["T_xdom"]}.items():
        if all(sp in out["not_tested"] for sp in sps):
            P[q] = "NOT TESTED (floor)"
    out["mean_retrieval"] = mret
    od = ROOT / "results" / cfg["namespace"] / "summary.json"
    if od.exists():
        raise SystemExit(f"refusing to overwrite {od}")
    od.write_text(json.dumps(out, indent=1))
    for a in arms:
        print(a, {sp: round(tab(a, sp), 3) for sp in TESTS}, "ret", round(mret[a], 3), "cpu", round(out["cpu_s"][a]))
    print({k: v for k, v in P.items()})


if __name__ == "__main__":
    cmd, cfgp = sys.argv[1], sys.argv[2]
    cfg = json.loads(Path(cfgp).read_text())
    os.environ.setdefault("OMP_NUM_THREADS", str(cfg["threads"]))
    {"probe": lambda: cmd_probe(cfg), "tune": lambda: cmd_tune(cfg),
     "run": lambda: cmd_run(cfg, sys.argv[3], int(sys.argv[4])), "analyse": lambda: cmd_analyse(cfg)}[cmd]()

