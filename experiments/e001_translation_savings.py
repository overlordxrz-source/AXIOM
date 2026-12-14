"""E001 — Does structural translation produce net computational savings? (harness calibration)

Strata (family/kind/dist × size n), each instance rendered in one of three surface encodings (rotating), run
through every route; arms are composed from route costs:

  A0 direct            family-aware direct route (DPLL / Dijkstra / BFS)
  A1 forced-translate  family-aware: always try the cross-domain route; if its validity check refuses, pay the
                       refusal and fall back to direct
  A2 oracle-select     per instance min(direct, valid translation), recognition free  -- UPPER-BOUND REFERENCE
  A3 blind-library     no family given; tries [csp.2sat_scc, graph.hops_sat, csp.direct, graph.direct] in order,
                       paying for every failed parse and refused precondition; accepts the first answer whose
                       self-check is not FAIL
  C1 sham              csp.2sat_sham without validity check (negative control for mapping validity)

Usage:  .venv/bin/python experiments/e001_translation_savings.py --config configs/e001.json --out results/E001
        (--pilot runs the small pilot grid into scratch/)
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import platform
import random
import statistics
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from axiom.baselines.routes import ROUTES, NotApplicable  # noqa: E402
from axiom.costs import BudgetExceeded, Ledger  # noqa: E402
from axiom.representations import csp_text, graph_text  # noqa: E402
from axiom.universe import csp, graphs  # noqa: E402
from axiom.universe.core import derive_seed, instance_seed, make_blind  # noqa: E402
from axiom.verifiers.oracle import _two_sat_nx, _within_k, verify  # noqa: E402


def ground_truth(ci) -> str | None:
    """Oracle-side truth label for subgrouping (independent of every route, so censoring cannot bias it)."""
    st = ci.structure
    if ci.family == "csp":
        if all(len(c) <= 2 for c in st["clauses"]):
            return "SAT" if _two_sat_nx(st["n"], st["clauses"]) else "UNSAT"
        return None  # mixed: labelled later from verified answers
    if ci.kind == "hop_reach":
        return "YES" if _within_k(st["n"], st["edges"], st["s"], st["t"], st["k"]) else "NO"
    return None

BLIND_LIBRARY = ["csp.2sat_scc", "graph.hops_sat", "csp.direct", "graph.direct"]


def run_route(name: str, text: str, budget: int, repeats: int) -> dict:
    """Run a route; ops must be identical across repeats (determinism check); ns = median."""
    ops_seen, ns_seen, out = None, [], None
    for rep in range(repeats):
        led = Ledger(budget=budget)
        status = "ok"
        ans = None
        try:
            ans = ROUTES[name](text, led)
        except NotApplicable:
            status = "not_applicable"
        except BudgetExceeded:
            status = "budget"
        except Exception as e:  # parse failures of a foreign family count as "parse_fail"
            status = "parse_fail" if e.__class__.__name__ == "ParseError" else f"error:{e.__class__.__name__}:{e}"
        ops = dict(led.ops)
        if ops_seen is None:
            ops_seen = ops
        elif ops != ops_seen:
            raise RuntimeError(f"non-deterministic op count in {name}")
        ns_seen.append(led.total_ns())
        out = {"route": name, "status": status, "ops": ops, "total_ops": sum(ops.values()), "answer": ans,
               "ns_stages_last": dict(led.ns)}
        if status != "ok":
            break  # do not repeat refusals/censored runs
    out["ns"] = int(statistics.median(ns_seen))
    return out


def make_instance(stratum: dict, n: int, i: int, tag: str):
    fam, kind = stratum["family"], stratum["kind"]
    seed = instance_seed(tag, "e001", fam, kind, n, i)
    if fam == "csp":
        ci = csp.generate(kind, n, seed, alpha=stratum.get("alpha", 1.0), q3=stratum.get("q3", 0.1))
        encs = csp_text.ENCODINGS
        r = csp_text.render(ci, encs[i % 3], derive_seed(seed, "render"))
    else:
        ci = graphs.generate(kind, n, seed, out_deg=stratum.get("out_deg", 3.0))
        encs = graph_text.ENCODINGS
        r = graph_text.render(ci, encs[i % 3], derive_seed(seed, "render"))
    return ci, r


def evaluate(cfg: dict, out_dir: pathlib.Path, pilot: bool) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    raw = (out_dir / "raw.jsonl").open("w")
    budget, repeats = cfg["budget_ops"], cfg["timing_repeats"]
    t_start = time.time()
    for stratum in cfg["strata"]:
        fam = stratum["family"]
        direct = f"{fam}.direct"
        trans = "csp.2sat_scc" if fam == "csp" else "graph.hops_sat"
        sizes = stratum["pilot_sizes"] if pilot else stratum["sizes"]
        per = cfg["pilot_per_cell"] if pilot else cfg["per_cell"]
        for n in sizes:
            for i in range(per):
                ci, r = make_instance(stratum, n, i, cfg["universe_tag"] + ("-pilot" if pilot else ""))
                text = make_blind(r).text
                rec = {"stratum": stratum["name"], "n": n, "i": i, "encoding": r.encoding,
                       "canonical_id": ci.canonical_id()}
                routes = {direct: run_route(direct, text, budget, repeats),
                          trans: run_route(trans, text, budget, repeats)}
                if fam == "csp":
                    routes["csp.2sat_sham"] = run_route("csp.2sat_sham", text, budget, 1)
                # blind library walk: reuse runs when the same route was already executed
                walk = []
                for rn in BLIND_LIBRARY:
                    res = routes.get(rn) or run_route(rn, text, budget, 1)
                    routes.setdefault(rn, res)
                    walk.append(rn)
                    if res["status"] == "ok" and (res["answer"] or {}).get("self_check") != "FAIL":
                        break
                rec["blind_walk"] = walk
                # ground truth for every answered route (not charged)
                for rn, res in routes.items():
                    if res["status"] == "ok":
                        v = verify(r, res["answer"])
                        res["verdict"] = {"correct": v.correct, "status": v.status, "reason": v.reason}
                        a = res["answer"]
                        res["answer_summary"] = {k: a[k] for k in ("sat", "reachable", "self_check") if k in a}
                        if "path" in a:
                            res["answer_summary"]["path_len"] = None if a["path"] is None else len(a["path"]) - 1
                    res.pop("answer", None)
                rec["routes"] = routes
                rec["truth"] = ground_truth(ci)
                if rec["truth"] is None and fam == "csp":
                    for res in routes.values():
                        if res["status"] == "ok" and res["verdict"]["status"] != "unverified" and res["verdict"]["correct"]:
                            rec["truth"] = "SAT" if res["answer_summary"]["sat"] else "UNSAT"
                            break
                raw.write(json.dumps(rec) + "\n")
            raw.flush()
            print(f"[{time.time() - t_start:7.1f}s] {stratum['name']} n={n} done", flush=True)
    raw.close()


# -------------------------------------------------------------------------------------------------------------
# Analysis

def arm_costs(rec: dict, metric: str) -> dict:
    fam = "csp" if rec["stratum"].startswith("csp") else "graph"
    R = rec["routes"]
    d = R[f"{fam}.direct"]
    t = R["csp.2sat_scc" if fam == "csp" else "graph.hops_sat"]
    if metric == "ops":
        m = lambda res: res["total_ops"]  # noqa: E731
        parse_of = lambda res: res["ops"]["parse"]  # noqa: E731
    elif metric == "ops_xparse":
        m = lambda res: res["total_ops"] - res["ops"]["parse"]  # noqa: E731
        parse_of = lambda res: 0  # noqa: E731
    else:
        m = lambda res: res["ns"]  # noqa: E731
        parse_of = lambda res: res["ns_stages_last"]["parse"]  # noqa: E731
    A0 = m(d)
    if t["status"] == "ok":
        A1 = m(t)
    else:  # refusal (or budget) then fall back
        A1 = m(t) + A0
    valid_t = t["status"] == "ok" and t.get("verdict", {}).get("correct", False)
    rec_cost = t["ns_stages_last"]["recognise"] if metric == "ns" else t["ops"]["recognise"]
    A2 = min(A0, m(t) - rec_cost) if valid_t else A0
    A3 = sum(m(R[rn]) for rn in rec["blind_walk"])
    # A3s (amendment): parse shared across routes of one family; only the first parse per family is paid
    seen_fam: set = set()
    A3s = 0
    for rn in rec["blind_walk"]:
        f = rn.split(".")[0]
        A3s += m(R[rn]) - (parse_of(R[rn]) if f in seen_fam else 0)
        seen_fam.add(f)
    return {"A0": A0, "A1": A1, "A2": A2, "A3": A3, "A3s": A3s,
            "censored_direct": d["status"] == "budget", "censored_trans": t["status"] == "budget"}


def bootstrap_geo_ratio(num: list[float], den: list[float], reps: int, seed: int) -> tuple[float, float, float]:
    logs = [math.log(a / b) for a, b in zip(num, den)]
    est = math.exp(statistics.fmean(logs))
    rng = random.Random(seed)
    k = len(logs)
    boots = sorted(math.exp(statistics.fmean(rng.choice(logs) for _ in range(k))) for _ in range(reps))
    return est, boots[int(0.025 * reps)], boots[int(0.975 * reps) - 1]


def analyse(out_dir: pathlib.Path, cfg: dict) -> dict:
    recs = [json.loads(l) for l in (out_dir / "raw.jsonl").open()]
    summary = {"n_records": len(recs), "strata": {}, "correctness": {}, "errors": {}}
    # correctness and error accounting per route
    corr: dict = {}
    for rec in recs:
        for rn, res in rec["routes"].items():
            c = corr.setdefault(rn, {"ok": 0, "correct": 0, "wrong": 0, "unverified": 0, "not_applicable": 0,
                                     "budget": 0, "parse_fail": 0, "error": 0})
            st = res["status"]
            if st == "ok":
                c["ok"] += 1
                v = res["verdict"]
                if v["status"] == "unverified":
                    c["unverified"] += 1
                elif v["correct"]:
                    c["correct"] += 1
                else:
                    c["wrong"] += 1
            elif st.startswith("error"):
                c["error"] += 1
                summary["errors"].setdefault(rn, []).append(st)
            else:
                c[st] += 1
    summary["correctness"] = corr
    # cost ratios per stratum, n, and truth subgroup
    groups: dict = {}
    for rec in recs:
        fam = "csp" if rec["stratum"].startswith("csp") else "graph"
        truth = rec.get("truth")
        for sub in ("all", truth):
            if sub is None:
                continue
            groups.setdefault((rec["stratum"], rec["n"], sub), []).append(rec)
    for (sname, n, sub), rs in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][2], kv[0][1])):
        row = {"count": len(rs)}
        for metric in ("ops", "ops_xparse", "ns"):
            costs = [arm_costs(r, metric) for r in rs]
            base = [max(c["A0"], 1) for c in costs]
            for arm in ("A1", "A2", "A3", "A3s"):
                est, lo, hi = bootstrap_geo_ratio([max(c[arm], 1) for c in costs], base, cfg["bootstrap_reps"],
                                                  derive_seed(sname, n, sub, arm, metric))
                row[f"{arm}/A0_{metric}"] = [round(est, 4), round(lo, 4), round(hi, 4)]
            row[f"A0_median_{metric}"] = statistics.median(c["A0"] for c in costs)
            if metric == "ops":
                row["censored_direct"] = sum(c["censored_direct"] for c in costs)
                row["censored_trans"] = sum(c["censored_trans"] for c in costs)
                row["trans_wins_frac"] = round(sum(c["A1"] < c["A0"] for c in costs) / len(costs), 3)
        # stage breakdown (median ops) for direct and translation
        fam = "csp" if sname.startswith("csp") else "graph"
        for rn in (f"{fam}.direct", "csp.2sat_scc" if fam == "csp" else "graph.hops_sat"):
            ok = [r["routes"][rn] for r in rs if r["routes"][rn]["status"] == "ok"]
            if ok:
                row[f"stages_median_{rn}"] = {s: statistics.median(x["ops"][s] for x in ok) for s in ok[0]["ops"]}
        summary["strata"].setdefault(sname, {}).setdefault(sub, {})[n] = row
    return summary


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(ROOT / "configs" / "e001.json"))
    ap.add_argument("--out", default=str(ROOT / "results" / "E001"))
    ap.add_argument("--pilot", action="store_true")
    ap.add_argument("--analyse-only", action="store_true")
    a = ap.parse_args()
    cfg = json.loads(pathlib.Path(a.config).read_text())
    out = pathlib.Path(a.out)
    if out.exists() and (out / "raw.jsonl").exists() and not a.analyse_only and not a.pilot:
        raise SystemExit(f"{out} already holds evidence; refusing to overwrite (write reruns to scratch/)")
    if not a.analyse_only:
        meta = {"config": cfg, "pilot": a.pilot, "started": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "python": platform.python_version(), "machine": platform.machine(),
                "commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                         text=True).stdout.strip(),
                "dirty": bool(subprocess.run(["git", "status", "--porcelain", "axiom", "experiments", "configs"],
                                             cwd=ROOT, capture_output=True, text=True).stdout.strip())}
        out.mkdir(parents=True, exist_ok=True)
        (out / "meta.json").write_text(json.dumps(meta, indent=1))
        evaluate(cfg, out, a.pilot)
    summary = analyse(out, cfg)
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary["correctness"], indent=1))
    if summary["errors"]:
        print("ERRORS:", json.dumps(summary["errors"])[:2000])


if __name__ == "__main__":
    main()
