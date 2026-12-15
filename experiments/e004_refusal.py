"""E004: refusal-aware representation selection (see research/preregistrations/E004.md).

  python experiments/e004_refusal.py measure CONFIG SPLIT SHARD NSHARD   -> results/<ns>/raw_<split>_<shard>.jsonl
  python experiments/e004_refusal.py analyse CONFIG                       -> results/<ns>/summary.json
Every route is run on every instance (all costs measured); arms are composed offline from those measurements, so
every arm is charged exactly the measured cost of the routes it would have tried, in order.
Routes: pse (repair probe + Gauss refutation; refuses if it cannot refute), e0g (exact recovery + Gauss; refuses if
it cannot refute), psex (Pse XORs + residual handed to CMS X1f; SAT models reconstructed and verified), cms (X1),
kis (Kissat 4.0.4). Solver time-outs are refusals charged their full cap.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import statistics as st
import subprocess
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from axiom.baselines.external import run_cms, run_kissat  # noqa: E402
from axiom.costs import Ledger  # noqa: E402
from axiom.selection.tree import RegressionTree  # noqa: E402
from axiom.solvers.gf2 import gauss  # noqa: E402
from axiom.solvers.xor_partial import recover_partial  # noqa: E402
from axiom.solvers.xor_repair import eliminate_pure_pairs, reconstruct, recover_subsumption  # noqa: E402
from axiom.universe.csp import generate_tseitin_corrupt, generate_tseitin_hidden  # noqa: E402

ROUTES = ("pse", "e0g", "psex", "cms", "kis")


def seed_of(*parts):
    return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:8], 16)


def codes(cl):
    return [[2 * (abs(l) - 1) + (l < 0) for l in c] for c in cl]


def rand3sat(n, ratio, seed):
    r = random.Random(seed)
    return [[(v + 1) * (1 if r.random() < 0.5 else -1) for v in r.sample(range(n), 3)] for _ in range(int(round(ratio * n)))]


def make(fam, V, i, ns, split):
    s = seed_of(ns, split, fam["name"], V, i)
    if fam["kind"] == "hidden":
        n, cl, _ = generate_tseitin_hidden(V, s, fam["rho"], fam["mode"], fam["g"], parity=fam["parity"])
    elif fam["kind"] == "corrupt":
        c = generate_tseitin_corrupt(V, s, fam["parity"], "flip", fam["g"])
        n, cl = c.structure["n"], c.structure["clauses"]
    else:
        n = int(round(V * 1.5))  # Tseitin on a cubic graph has 1.5 V edge variables; match the variable count
        cl = rand3sat(n, fam["ratio"], s)
    return n, cl, s


def features(n, cl):
    """Cheap surface features (timed and charged): size, density, width histogram, and the XOR-shape signature
    (fraction of clauses in blocks of 4 width-3 clauses over the same variable set with a single parity class)."""
    t0 = time.process_time_ns()
    m = len(cl)
    w = Counter(len(c) for c in cl)
    groups = defaultdict(list)
    for c in cl:
        if len(c) == 3:
            groups[tuple(sorted(abs(l) for l in c))].append(sum(l < 0 for l in c) % 2)
    xs = sum(len(v) for v in groups.values() if len(v) == 4 and len(set(v)) == 1)
    pos = sum(l > 0 for c in cl for l in c)
    tot = sum(len(c) for c in cl)
    f = [n, m, m / max(n, 1), w.get(2, 0) / m, w.get(3, 0) / m, xs / m, pos / max(tot, 1)]
    return f, (time.process_time_ns() - t0) / 1e9


FEATURE_NAMES = ["n", "m", "m_over_n", "frac_w2", "frac_w3", "xor_shape_frac", "pos_frac"]


def verify(cl, model):
    return all(any(model[abs(l) - 1] == (l > 0) for l in c) for c in cl)


def run_routes(n, cl, T):
    cc = codes(cl)
    out = {}
    # pse / psex share the probe
    led = Ledger()
    t0 = time.process_time_ns()
    el, stack, _ = eliminate_pure_pairs(n, cc, led)
    eqs, res, stt = recover_subsumption(n, el, led)
    probe_s = (time.process_time_ns() - t0) / 1e9
    t0 = time.process_time_ns()
    consistent, payload = gauss(n, eqs, Ledger()) if eqs else (True, None)
    ok = None
    if not consistent:
        acc = rhs = 0
        for k in payload:
            vs, r = eqs[k]
            for v in vs:
                acc ^= 1 << v
            rhs ^= r
        ok = acc == 0 and rhs == 1
    g_s = (time.process_time_ns() - t0) / 1e9
    out["pse"] = {"status": ("UNSAT" if ok else "BADCERT") if not consistent else "REFUSE", "cpu_s": probe_s + g_s,
                  "n_eqs": len(eqs), "coverage": 4 * len(eqs) / max(len(cc), 1)}
    if not consistent:
        out["psex"] = {"status": "UNSAT", "cpu_s": probe_s + g_s, "via": "gauss"}
    else:
        r = run_cms(n, res, "X1f", T, seed=0, xors=eqs)
        stt2 = r["status"]
        if stt2 == "SAT":
            full = reconstruct(r["model"], stack)
            stt2 = "SAT" if verify(cl, full) else "BADMODEL"
        out["psex"] = {"status": stt2, "cpu_s": probe_s + g_s + r["cpu_s"], "via": "cms"}
    # e0g: exact recovery only
    t0 = time.process_time_ns()
    eqs0, res0, _ = recover_partial(n, cc, Ledger())
    cons0, _ = gauss(n, eqs0, Ledger()) if eqs0 else (True, None)
    out["e0g"] = {"status": "REFUSE" if cons0 else "UNSAT", "cpu_s": (time.process_time_ns() - t0) / 1e9}
    for name, fn in (("cms", lambda: run_cms(n, cc, "X1", T, seed=0)), ("kis", lambda: run_kissat(n, cc, T, seed=0))):
        r = fn()
        s_ = r["status"]
        if s_ == "SAT" and not verify(cl, r["model"]):
            s_ = "BADMODEL"
        out[name] = {"status": "REFUSE" if s_ == "TIMEOUT" else s_, "cpu_s": r["cpu_s"], "conflicts": r.get("conflicts")}
    return out


def interp_start_cpu():
    """CPU of a fresh interpreter importing the probe modules (charged to Python routes under symmetric accounting)."""
    import resource
    b = resource.getrusage(resource.RUSAGE_CHILDREN)
    subprocess.run([sys.executable, "-I", "-c", "import sys; sys.path.insert(0, %r); import axiom.solvers.xor_repair, "
                    "axiom.solvers.gf2, axiom.solvers.xor_partial" % str(ROOT)], check=True)
    a = resource.getrusage(resource.RUSAGE_CHILDREN)
    return (a.ru_utime - b.ru_utime) + (a.ru_stime - b.ru_stime)


def measure(cfg, split, shard, nshard):
    od = ROOT / "results" / cfg["namespace"]
    od.mkdir(parents=True, exist_ok=True)
    raw = od / f"raw_{split}_{shard}.jsonl"
    if raw.exists():
        sys.exit(f"refusing to overwrite {raw}")
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = bool(subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT, capture_output=True,
                                text=True).stdout.strip())
    istart = st.median(interp_start_cpu() for _ in range(5))
    jobs = [(fam, V, i) for fam in cfg["families"] for V in cfg["sizes"][split] for i in range(cfg["per_cell"])]
    jobs = [j for k, j in enumerate(jobs) if k % nshard == shard]
    with raw.open("w") as f:
        for fam, V, i in jobs:
            n, cl, s = make(fam, V, i, cfg["namespace"], split)
            feat, feat_s = features(n, cl)
            rec = {"family": fam["name"], "V": V, "i": i, "seed": s, "n": n, "m": len(cl), "features": feat,
                   "feat_s": feat_s, "routes": run_routes(n, cl, cfg["maxtime"]), "interp_start_s": istart,
                   "commit": commit, "dirty": dirty, "split": split}
            sts = {r["status"] for r in rec["routes"].values() if r["status"] in ("SAT", "UNSAT")}
            bad = [k for k, r in rec["routes"].items() if r["status"] in ("BADCERT", "BADMODEL")]
            rec["truth"] = sts.pop() if len(sts) == 1 else ("CONFLICT" if sts else "UNKNOWN")
            f.write(json.dumps(rec) + "\n")
            f.flush()
            if rec["truth"] == "CONFLICT" or bad:
                sys.exit(f"STOP: wrong answer or bad certificate/model {rec['family']} V={V} i={i} {bad}")


# --------------------------------------------------------------------------------------------- arms (offline)

PY_ROUTES = ("pse", "e0g", "psex")


def rcost(rec, r, conv, cap=None):
    """Cost of trying route r. conv 'symmetric' charges Python routes an interpreter start; cap = time budget."""
    x = rec["routes"][r]
    c = x["cpu_s"] + (rec["interp_start_s"] if conv == "symmetric" and r in PY_ROUTES else 0.0)
    ans = x["status"] in ("SAT", "UNSAT")
    if cap is not None and r in ("cms", "kis", "psex") and c > cap:
        return cap, False
    return c, ans


def run_chain(rec, chain, conv, cap=None, budgets=None, extra=0.0):
    tot, tried = extra, []
    for k, r in enumerate(chain):
        c, ans = rcost(rec, r, conv, cap)
        if budgets and r in budgets and k < len(chain) - 1 and c > budgets[r]:
            c, ans = budgets[r], False
        tot += c
        tried.append(r)
        if ans:
            return tot, True, tried
    return tot, False, tried


def guard_chains(rec, kind, thr):
    f = rec["features"]
    cov = rec["routes"]["pse"]["coverage"]
    if kind == "B1":  # probe-then-decide (E003b G-applic): pse first; if it refuses, coverage decides the fallback
        return ["pse", "psex", "kis", "cms"] if cov >= thr else ["pse", "kis", "cms"]
    if kind == "B2":  # cheap surface guard: XOR-shaped -> cascade, else straight to Kissat
        return ["pse", "kis", "cms"] if f[5] >= 0.2 else ["kis", "cms"]
    if kind == "B3":  # B2 then B1
        return guard_chains(rec, "B1", thr) if f[5] >= 0.2 else ["kis", "cms"]


def learned(train, conv):
    """Per route: P(answers) and log-cost given it answers (regression trees on the charged surface features).
    Chain order: ascending expected cost per unit success probability, E[c_r] / P_r (sequential-testing rule)."""
    X = np.array([r["features"] for r in train])
    models = {}
    for rt in ROUTES:
        a = np.array([1.0 if r["routes"][rt]["status"] in ("SAT", "UNSAT") else 0.0 for r in train])
        c = np.array([math.log(max(rcost(r, rt, conv)[0], 1e-5)) for r in train])
        models[rt] = (RegressionTree(4, 8).fit(X, a), RegressionTree(4, 8).fit(X, c))
    return models


def learned_chain(models, rec):
    x = rec["features"]
    sc = []
    for rt, (pa, pc) in models.items():
        p = min(max(pa.predict_one(x), 0.01), 1.0)
        sc.append((math.exp(pc.predict_one(x)) / p, rt))
    return [rt for _, rt in sorted(sc)]


def arm_costs(recs, train, conv, cap, thr, q):
    models = learned(train, conv)
    single = {rt: np.mean([run_chain(r, [rt, "kis", "cms"], conv)[0] for r in train]) for rt in ("cms", "kis")}
    a0 = min(single, key=single.get)
    budgets = {}
    for rt in ROUTES:  # D: per-route budget = q-quantile of cost when it answers (train)
        cs = [rcost(r, rt, conv)[0] for r in train if r["routes"][rt]["status"] in ("SAT", "UNSAT")]
        budgets[rt] = float(np.quantile(cs, q)) if cs else 0.0
    out = defaultdict(list)
    for r in recs:
        fs = r["feat_s"]
        out["A0"].append(run_chain(r, [a0, "cms" if a0 == "kis" else "kis"], conv, cap))
        out["A1"].append(run_chain(r, ["pse", "kis", "cms"], conv, cap))
        for g in ("B1", "B2", "B3"):
            out[g].append(run_chain(r, guard_chains(r, g, thr), conv, cap, extra=fs if g in ("B2", "B3") else 0.0))
        ch = learned_chain(models, r)
        if ch[-1] not in ("kis", "cms"):
            ch = [x for x in ch if x not in ("kis", "cms")] + ["kis", "cms"]
        out["C"].append(run_chain(r, ch, conv, cap, extra=fs))
        out["D"].append(run_chain(r, ch, conv, cap, budgets=budgets, extra=fs))
        best = min((rcost(r, rt, conv, cap)[0] for rt in ROUTES if rcost(r, rt, conv, cap)[1]), default=None)
        out["ORA"].append((best if best is not None else float("nan"), best is not None, []))
    return out, {"A0_route": a0, "budgets_D": budgets}


def analyse(cfg):
    od = ROOT / "results" / cfg["namespace"]
    load = lambda sp: [json.loads(x) for f in sorted(od.glob(f"raw_{sp}_*.jsonl")) for x in f.read_text().splitlines()]  # noqa: E731
    train, test = load("train"), load("test")
    res = {"n": {"train": len(train), "test": len(test)},
           "truth": {f"{k[0]}|{k[1]}": v for k, v in Counter((r["family"], r["truth"]) for r in test).items()}}
    rng = np.random.default_rng(cfg["bootstrap_seed"])
    strata = defaultdict(list)
    for k, r in enumerate(test):
        strata[(r["family"], r["V"])].append(k)
    for conv in ("symmetric", "inprocess"):
        for cap in cfg["caps"]:
            out, info = arm_costs(test, train, conv, cap, cfg["guard_thr"], cfg["D_quantile"])
            C = {a: np.array([x[0] for x in v]) for a, v in out.items()}
            solved = {a: float(np.mean([x[1] for x in v])) for a, v in out.items()}
            base = [a for a in ("A0", "A1", "B1", "B2", "B3")]
            best = min(base, key=lambda a: C[a].mean())
            block = {"info": info, "mean": {a: float(C[a].mean()) for a in C}, "solved": solved,
                     "median": {a: float(np.median(C[a])) for a in C}, "best_baseline": best}
            for a in ("C", "D"):
                ratios = []
                for _ in range(cfg["bootstrap"]):
                    idx = np.concatenate([rng.choice(v, len(v)) for v in strata.values()])
                    ratios.append(C[a][idx].mean() / C[best][idx].mean())
                pr = C[a] / np.maximum(C[best], 1e-6)
                block[f"{a}_vs_best"] = {"ratio_of_means": float(C[a].mean() / C[best].mean()),
                                         "ci": [float(np.quantile(ratios, 0.025)), float(np.quantile(ratios, 0.975))],
                                         "median_ratio": float(np.median(pr)), "geo_mean_ratio": float(np.exp(np.mean(np.log(np.maximum(pr, 1e-9)))))}
                block[f"{a}_wins"] = block[f"{a}_vs_best"]["ci"][1] < 1 and block[f"{a}_vs_best"]["median_ratio"] < 1
            block["tails"] = {a: {"p90": float(np.quantile(C[a], 0.9)), "p99": float(np.quantile(C[a], 0.99)),
                                  "top10_share": float(np.sort(C[a])[::-1][:max(1, len(C[a]) // 10)].sum() / C[a].sum())} for a in C}
            # guard exercise: fraction of instances where each guard's chain differs from A1's, and its cost effect
            ex = {}
            for g in ("B1", "B2", "B3"):
                diff = [k for k, r in enumerate(test) if guard_chains(r, g, cfg["guard_thr"]) != ["pse", "kis", "cms"]]
                ex[g] = {"differs_frac": len(diff) / len(test),
                         "cost_delta_when_differs": float(np.mean([C[g][k] - C["A1"][k] for k in diff])) if diff else None,
                         "worse_count": int(sum(C[g][k] > C["A1"][k] for k in diff))}
            block["guard_exercise"] = ex
            res[f"{conv}|cap{cap}"] = block
    p = od / "summary.json"
    if p.exists():
        sys.exit(f"refusing to overwrite {p}")
    p.write_text(json.dumps(res, indent=1))
    prim = res[f"symmetric|cap{max(cfg['caps'])}"]
    print(json.dumps({k: prim[k] for k in ("mean", "median", "solved", "best_baseline", "C_vs_best", "D_vs_best", "C_wins",
                                           "D_wins", "guard_exercise")}, indent=1))


if __name__ == "__main__":
    cmd, cfg = sys.argv[1], json.loads(Path(sys.argv[2]).read_text())
    if cmd == "measure":
        measure(cfg, sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    else:
        analyse(cfg)
