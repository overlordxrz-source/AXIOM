"""E003b: applicability boundaries, repair probes and deterministic guards on hidden XOR structure, with corruption
and difficulty separated by measurement. Preregistration: research/preregistrations/E003b.md (registry "E003b").

measure: per instance, run
    CMS X2ref (seed 1; hardness reference, never a compared arm), X2, X1, X1f on the original CNF;
    probes E0 / Ps / Pe / Pse (Python, charged in ops and process CPU), each followed by
      a Gauss consistency check of the recovered equations (+ certificate check if inconsistent) and
      a CMS run on native XORs + residual with the X1f flags (always run, so the no-guard arm is measured too).
analyse: compose arms offline, statistics per (mode, g, hardness bin) stratum and per cell.

usage:
  .venv/bin/python experiments/e003b_hidden_structure.py measure --config configs/e003b.json --shard 0/2 --out results/E003b
  .venv/bin/python experiments/e003b_hidden_structure.py analyse --config configs/e003b.json --out results/E003b
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import random
import statistics
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from axiom.baselines.external import run_cms  # noqa: E402
from axiom.costs import Ledger  # noqa: E402
from axiom.solvers.gf2 import gauss  # noqa: E402
from axiom.solvers.xor_partial import recover_partial  # noqa: E402
from axiom.solvers.xor_repair import eliminate_pure_pairs, recover_subsumption  # noqa: E402
from axiom.universe.csp import generate_tseitin_hidden  # noqa: E402

PROBES = ("E0", "Ps", "Pe", "Pse")
ESTABLISHED = ("X2", "X1", "X1f")
BINS = [(0, 1e2), (1e2, 1e3), (1e3, 1e4), (1e4, 1e5), (1e5, math.inf)]
BIN_NAMES = ["<1e2", "1e2-1e3", "1e3-1e4", "1e4-1e5", ">=1e5"]


def seed_of(*parts) -> int:
    return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:15], 16)


def codes(clauses):
    return [[2 * (abs(l) - 1) + (0 if l > 0 else 1) for l in c] for c in clauses]


def cells(cfg):
    out = []
    for V in cfg["V"]:
        for rho in cfg["rho"]:
            out.append(("none", 0, rho, V))
            for mode in cfg["modes"]:
                for g in cfg["g"]:
                    if g > 0:
                        out.append((mode, g, rho, V))
    return out


def run_probe(name, n, cl):
    led = Ledger()
    t0 = time.process_time_ns()
    if name == "E0":
        eqs, res, st = recover_partial(n, cl, led)
    elif name == "Ps":
        eqs, res, st = recover_subsumption(n, cl, led)
    elif name == "Pe":
        out, stack, est = eliminate_pure_pairs(n, cl, led)
        eqs, res, st = recover_partial(n, out, led)
        st = {**st, **est}
    else:
        out, stack, est = eliminate_pure_pairs(n, cl, led)
        eqs, res, st = recover_subsumption(n, out, led)
        st = {**st, **est}
    probe_ns = time.process_time_ns() - t0
    probe_ops = led.total_ops()
    gled = Ledger()
    t0 = time.process_time_ns()
    consistent, payload = gauss(n, eqs, gled) if eqs else (True, None)
    gauss_ns = time.process_time_ns() - t0
    cert_ok, cert_ns = None, 0
    if not consistent:
        t0 = time.process_time_ns()
        acc, rhs = 0, 0
        for k in payload:  # certificate: the listed rows sum to 0 = 1
            vs, r = eqs[k]
            for v in vs:
                acc ^= 1 << v
            rhs ^= r
        cert_ok = acc == 0 and rhs == 1
        cert_ns = time.process_time_ns() - t0
    return {"eqs": eqs, "res": res, "stats": st, "probe_s": probe_ns / 1e9, "probe_ops": probe_ops,
            "gauss_s": gauss_ns / 1e9, "gauss_ops": gled.total_ops(), "consistent": consistent,
            "cert_ok": cert_ok, "cert_s": cert_ns / 1e9}


def slim_cms(r):
    return {k: r.get(k) for k in ("status", "cpu_s", "conflicts", "propagations", "decisions", "gauss_matrices_used")}


def measure(cfg, shard, nshard, out: Path):
    out.mkdir(parents=True, exist_ok=True)
    raw = out / f"raw_{shard}.jsonl"
    if raw.exists():
        sys.exit(f"refusing to overwrite {raw}")
    meta = {"commit": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
            "dirty": bool(subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout.strip()),
            "config": cfg, "shard": f"{shard}/{nshard}", "started": time.strftime("%Y-%m-%d %H:%M:%S")}
    (out / f"meta_{shard}.json").write_text(json.dumps(meta, indent=1))
    T = cfg["cms_maxtime"]
    t_start = time.time()
    jobs = [(c, i) for c in cells(cfg) for i in range(cfg["per_cell"])]
    jobs = [j for k, j in enumerate(jobs) if k % nshard == shard]
    with raw.open("w") as f:
        for k, ((mode, g, rho, V), i) in enumerate(jobs):
            seed = seed_of(cfg["namespace"], mode, g, rho, V, i)
            n, cl_d, gm = generate_tseitin_hidden(V, seed, rho, "shorten" if mode == "none" else mode, g)
            cl = codes(cl_d)
            rec = {"mode": mode, "g": g, "rho": rho, "V": V, "i": i, "seed": seed, "n": n, "m": len(cl),
                   "hidden": gm["hidden"], "cms": {}, "probes": {}}
            rec["cms"]["X2ref"] = slim_cms(run_cms(n, cl, "X2", T, seed=1))
            for c in ESTABLISHED:
                rec["cms"][c] = slim_cms(run_cms(n, cl, c, T, seed=0))
            cache = {}
            for p in PROBES:
                pr = run_probe(p, n, cl)
                key = hashlib.sha256(json.dumps([sorted(map(sorted, pr["res"])), sorted(pr["eqs"])]).encode()).hexdigest()
                if key not in cache:
                    cache[key] = slim_cms(run_cms(n, pr["res"], "X1f", T, seed=0, xors=pr["eqs"]))
                pr["cms_x"] = cache[key]
                pr["cms_x_shared"] = sum(1 for q in rec["probes"].values() if q.get("_key") == key) > 0
                pr["_key"] = key
                pr["n_eqs"] = len(pr["eqs"])
                pr["n_res"] = len(pr["res"])
                del pr["eqs"], pr["res"]
                rec["probes"][p] = pr
            # correctness: every instance is UNSAT by construction; X2ref must agree; any SAT must carry a model
            answers = [rec["cms"][c]["status"] for c in rec["cms"]] + [q["cms_x"]["status"] for q in rec["probes"].values()]
            refutes = [q["cert_ok"] for q in rec["probes"].values() if not q["consistent"]]
            rec["wrong"] = sum(1 for a in answers if a == "SAT") + sum(1 for r in refutes if r is False)
            rec["truth"] = "UNSAT"
            f.write(json.dumps(rec) + "\n")
            f.flush()
            if rec["wrong"]:
                print(f"WRONG ANSWER at {mode} g={g} rho={rho} V={V} i={i}; stopping", flush=True)
                sys.exit(2)
            if (k + 1) % 20 == 0 or k + 1 == len(jobs):
                print(f"[{time.time() - t_start:8.1f}s] shard {shard}: {k + 1}/{len(jobs)}", flush=True)


# ------------------------------------------------------------------------------------------------ analysis

def hardness(r):
    x = r["cms"]["X2ref"]
    return math.inf if x["status"] != "UNSAT" else (x["conflicts"] or 0.0)


def bin_of(h):
    for k, (lo, hi) in enumerate(BINS):
        if lo <= h < hi:
            return k
    return len(BINS) - 1


def arms(r, thr):
    """Per-instance (cpu_s, conflicts, solved_by_cms_stage) for every arm, composed offline."""
    A = {}
    for c in ESTABLISHED:
        x = r["cms"][c]
        A[c] = (x["cpu_s"], x["conflicts"] or 0.0, x["status"])
    for p in PROBES:
        q = r["probes"][p]
        x = q["cms_x"]
        A[p + "x"] = (q["probe_s"] + x["cpu_s"], x["conflicts"] or 0.0, x["status"])
        if not q["consistent"]:
            A[p + "g"] = (q["probe_s"] + q["gauss_s"] + q["cert_s"], 0.0, "UNSAT")
        else:
            A[p + "g"] = (q["probe_s"] + q["gauss_s"] + x["cpu_s"], x["conflicts"] or 0.0, x["status"])
    q = r["probes"]["Pse"]
    m_after = q["stats"].get("clauses_after", r["m"])
    cover = 1 - q["n_res"] / max(m_after, 1)
    if not q["consistent"]:
        A["Gapp"] = (q["probe_s"] + q["gauss_s"] + q["cert_s"], 0.0, "UNSAT")
    elif cover >= thr:
        x = q["cms_x"]
        A["Gapp"] = (q["probe_s"] + q["gauss_s"] + x["cpu_s"], x["conflicts"] or 0.0, x["status"])
    else:
        x = r["cms"]["X2"]
        A["Gapp"] = (q["probe_s"] + q["gauss_s"] + x["cpu_s"], x["conflicts"] or 0.0, x["status"])
    best = min(A, key=lambda a: A[a][0])
    A["ORA"] = A[best]
    return A


def summarise(vals):
    v = sorted(vals)
    tot = sum(v)
    k = max(1, int(math.ceil(0.1 * len(v))))
    return {"mean": statistics.fmean(v), "median": statistics.median(v),
            "p90": v[min(len(v) - 1, int(0.9 * len(v)))], "p99": v[min(len(v) - 1, int(0.99 * len(v)))],
            "top10_share": (sum(v[-k:]) / tot) if tot > 0 else 0.0}


def ratio_stats(rows, a, b, metric, rng, B):
    """rows: list of (cell, A dict). Ratio of means (stratified bootstrap by cell), median & geomean of
    per-instance ratios (with a floor of 1e-4 s / 1 conflict to keep zero-conflict ratios finite)."""
    idx = 0 if metric == "cpu" else 1
    floor = 1e-4 if metric == "cpu" else 1.0
    xs = [A[a][idx] for _, A in rows]
    ys = [A[b][idx] for _, A in rows]
    est = sum(xs) / sum(ys) if sum(ys) > 0 else math.nan
    per = [max(x, floor) / max(y, floor) for x, y in zip(xs, ys)]
    by = {}
    for (c, A) in rows:
        by.setdefault(c, []).append((A[a][idx], A[b][idx]))
    groups = list(by.values())
    bs = []
    for _ in range(B):
        sx = sy = 0.0
        for gr in groups:
            for _ in range(len(gr)):
                x, y = gr[rng.randrange(len(gr))]
                sx += x
                sy += y
        if sy > 0:
            bs.append(sx / sy)
    bs.sort()
    lo = bs[int(0.025 * len(bs))] if bs else math.nan
    hi = bs[int(0.975 * len(bs)) - 1] if bs else math.nan
    return {"ratio_of_means": [est, lo, hi], "median_ratio": statistics.median(per),
            "geomean_ratio": math.exp(statistics.fmean(math.log(p) for p in per)), "n": len(rows)}


def budget_table(rows, arm, caps):
    out = {}
    for cap in caps:
        solved = sum(1 for _, A in rows if A[arm][2] == "UNSAT" and A[arm][1] <= cap)
        capped = statistics.fmean(min(A[arm][1], cap) for _, A in rows)
        out[str(cap)] = {"solved_frac": solved / len(rows), "capped_mean_conflicts": capped}
    return out


def spearman(x, y):
    def rank(v):
        o = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    rx, ry = rank(x), rank(y)
    if len(set(rx)) < 2 or len(set(ry)) < 2:
        return math.nan
    mx, my = statistics.fmean(rx), statistics.fmean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den


def analyse(cfg, out: Path):
    recs = [json.loads(l) for f in sorted(out.glob("raw_*.jsonl")) for l in f.open()]
    rng = random.Random(cfg.get("boot_seed", 1))
    B = cfg["bootstrap"]
    thr = cfg["G_applic_cover"]
    caps = cfg["budget_caps"]
    S = {"n": len(recs), "wrong": sum(r["wrong"] for r in recs),
         "cms_status": {}, "refutes": {}, "certs_bad": 0}
    for r in recs:
        for c, x in r["cms"].items():
            S["cms_status"].setdefault(c, {}).setdefault(x["status"], 0)
            S["cms_status"][c][x["status"]] += 1
        for p, q in r["probes"].items():
            S["refutes"].setdefault(p, 0)
            S["refutes"][p] += 0 if q["consistent"] else 1
            S["certs_bad"] += 1 if (not q["consistent"] and not q["cert_ok"]) else 0
    rows = []
    for r in recs:
        r["_h"] = hardness(r)
        r["_bin"] = bin_of(r["_h"])
        rows.append(r)
    # hardness separation: spearman inside each (mode, V); g = 0 counted in every mode
    sep = {}
    for mode in cfg["modes"]:
        for V in cfg["V"]:
            rs = [r for r in rows if r["V"] == V and r["mode"] in (mode, "none")]
            h = [min(r["_h"], 1e9) for r in rs]
            sep[f"{mode}|{V}"] = {"spearman_h_rho": spearman(h, [r["rho"] for r in rs]),
                                  "spearman_h_g": spearman(h, [r["g"] for r in rs]),
                                  "median_h_by_rho_g": {f"{rho}|{g}": statistics.median(
                                      [min(r["_h"], 1e9) for r in rs if r["rho"] == rho and r["g"] == g])
                                      for rho in cfg["rho"] for g in [0] + cfg["g"]
                                      if any(r["rho"] == rho and r["g"] == g for r in rs)}}
    S["separation"] = sep
    # overlap: counts per (mode, g, bin)
    occ = {}
    for mode in cfg["modes"]:
        for g in [0] + cfg["g"]:
            for b in range(len(BINS)):
                k = sum(1 for r in rows if r["mode"] in ((mode,) if g else ("none",)) and r["g"] == g and r["_bin"] == b)
                occ[f"{mode}|{g}|{BIN_NAMES[b]}"] = k
    S["overlap_counts"] = occ
    # strata
    strata = {}
    names = None
    for mode in cfg["modes"]:
        for g in [0] + cfg["g"]:
            for b in range(len(BINS)):
                rs = [r for r in rows if r["mode"] in ((mode,) if g else ("none",)) and r["g"] == g and r["_bin"] == b]
                if len(rs) < cfg["min_stratum"]:
                    continue
                RA = [((r["mode"], r["g"], r["rho"], r["V"]), arms(r, thr)) for r in rs]
                names = list(RA[0][1])
                best = min(ESTABLISHED, key=lambda c: statistics.fmean(A[c][0] for _, A in RA))
                d = {"n": len(rs), "best_established": best, "cpu": {}, "conflicts": {}, "tail_cpu": {},
                     "budget": {}}
                for a in names:
                    d["tail_cpu"][a] = summarise([A[a][0] for _, A in RA])
                    d["budget"][a] = budget_table(RA, a, caps)
                    if a in ESTABLISHED and a == best:
                        continue
                    d["cpu"][f"{a}/best"] = ratio_stats(RA, a, best, "cpu", rng, B)
                    d["conflicts"][f"{a}/X2"] = ratio_stats(RA, a, "X2", "conflicts", rng, B)
                d["cpu"]["X1/X2"] = ratio_stats(RA, "X1", "X2", "cpu", rng, B)
                d["conflicts"]["X1/X2"] = ratio_stats(RA, "X1", "X2", "conflicts", rng, B)
                d["X1_median_conflicts"] = statistics.median(A["X1"][1] for _, A in RA)
                d["X2_median_conflicts"] = statistics.median(A["X2"][1] for _, A in RA)
                strata[f"{mode}|{g}|{BIN_NAMES[b]}"] = d
    S["strata"] = strata
    # whole test set
    RA = [((r["mode"], r["g"], r["rho"], r["V"]), arms(r, thr)) for r in rows]
    S["overall"] = {a: ratio_stats(RA, a, "ORA", "cpu", rng, B) for a in ("Gapp", "Pseg", "X2", "X1", "X1f")}
    S["overall_tail"] = {a: summarise([A[a][0] for _, A in RA]) for a in RA[0][1]}
    # Q4: X1 conflicts vs g inside bins >= 1e3, shorten
    q4 = {}
    for mode in cfg["modes"]:
        rs = [r for r in rows if r["mode"] in (mode, "none") and r["_bin"] >= 2]
        q4[mode] = {"spearman_X1conf_g": spearman([r["cms"]["X1"]["conflicts"] or 0 for r in rs], [r["g"] for r in rs]),
                    "n": len(rs)}
    S["Q4"] = q4
    (out / "summary.json").write_text(json.dumps(S, indent=1, default=float))
    print(json.dumps({"n": S["n"], "wrong": S["wrong"], "certs_bad": S["certs_bad"], "cms_status": S["cms_status"],
                      "refutes": S["refutes"], "Q4": q4}, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=("measure", "analyse"))
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--shard", default="0/1")
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    if a.phase == "measure":
        s, k = map(int, a.shard.split("/"))
        measure(cfg, s, k, Path(a.out))
    else:
        analyse(cfg, Path(a.out))


if __name__ == "__main__":
    main()
