"""E002 — learned blind route selection (H1-R2). Preregistration: experiments/registry.json, id "E002".

Two phases.
  measure  For every instance of a split, run every route of the library on the blind text (ops are exact and
           deterministic; CPU time = median of `timing_repeats`), verify every answer with the oracle (never
           charged), compute the surface features with a charged ledger, and record the cost of blind family
           detection (a failed CSP parse on graph texts).
  analyse  Train selectors on the *train* split (leave-one-encoding-out: the model that scores a test instance never
           saw that instance's encoding), compose every arm's cost per test instance, bootstrap confidence intervals
           stratified by (stratum, size) cell, and evaluate the preregistered criteria.

Library R (frozen): csp.direct, csp.2sat_scc, csp.xor_gauss, graph.direct, graph.hops_sat. Shams are not in R.
Arms (all blind except A2; all share one parse; every non-answer falls back to the family's direct route):
  A0b   always direct (blind detection + parse + direct)
  A2    oracle: per instance the cheapest *verified-correct* route, recognition free (reference, not achievable)
  A3s   fixed hand-written walk order [2sat_scc, xor_gauss] / [hops_sat], then direct
  S*    best static walk order, chosen on the train split by arithmetic mean ops (no features)
  M     learned: features + one regression tree per route on log(cost of choosing it); run the argmin
  M-    ablation of M without the two group features

Usage:
  .venv/bin/python experiments/e002_route_selection.py measure --config configs/e002.json --split train --out results/E002
  .venv/bin/python experiments/e002_route_selection.py measure --config configs/e002.json --split test  --out results/E002
  .venv/bin/python experiments/e002_route_selection.py analyse --config configs/e002.json --out results/E002
"""
from __future__ import annotations

import argparse
import itertools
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
sys.path.insert(0, str(ROOT / "experiments"))

from e001_translation_savings import run_route  # noqa: E402

from axiom.costs import Ledger  # noqa: E402
from axiom.representations import csp_text, graph_text  # noqa: E402
from axiom.selection.features import CSP_GENERIC, CSP_GROUP, GRAPH, csp_features, csp_group_features, graph_features  # noqa: E402
from axiom.selection.tree import RegressionTree  # noqa: E402
from axiom.universe import csp, graphs  # noqa: E402
from axiom.universe.core import derive_seed, instance_seed, make_blind  # noqa: E402
from axiom.verifiers.oracle import verify  # noqa: E402

LIB = {"csp": ["csp.direct", "csp.2sat_scc", "csp.xor_gauss"], "graph": ["graph.direct", "graph.hops_sat"]}
A3S_ORDER = {"csp": ["csp.2sat_scc", "csp.xor_gauss"], "graph": ["graph.hops_sat"]}
METRICS = ("ops", "ops_xparse", "ns")


# ---------------------------------------------------------------------------------------------------------------
# Instances

def make_instance(st: dict, size: int, i: int, tag: str, split: str):
    fam = st["family"]
    seed = instance_seed(tag, split, fam, st["name"], size, i)
    enc_i = i % 3
    if fam == "graph":
        ci = graphs.generate(st["kind"], size, seed, out_deg=st.get("out_deg", 3.0))
        r = graph_text.render(ci, graph_text.ENCODINGS[enc_i], derive_seed(seed, "render"))
    elif st["kind"] == "tseitin":
        ci = csp.generate_tseitin(size, seed, st["parity"], st.get("broken", False), st.get("broken_mode", "flip"))
        r = csp_text.render(ci, csp_text.ENCODINGS[enc_i], derive_seed(seed, "render"))
    else:
        ci = csp.generate(st["kind"], size, seed, alpha=st.get("alpha", 1.0), q3=st.get("q3", 0.1))
        r = csp_text.render(ci, csp_text.ENCODINGS[enc_i], derive_seed(seed, "render"))
    return ci, r


def blind_detect_and_features(text: str) -> dict:
    """Blind family detection (CSP parser first, then graph), then charged features. Returns costs and vectors."""
    led = Ledger()
    fam, obj = None, None
    with led.stage("parse"):
        try:
            obj = csp_text.detect_and_parse(text, led)[1]
            fam = "csp"
        except csp_text.ParseError:
            pass
    detect_ops, detect_ns = led.ops["parse"], led.ns["parse"]
    if fam is None:
        detect_extra_ops, detect_extra_ns = detect_ops, detect_ns  # failed CSP attempt is the extra cost
        obj = graph_text.detect_and_parse(text, Ledger())[1]          # this parse is the shared parse (charged in routes)
        fam = "graph"
    else:
        detect_extra_ops, detect_extra_ns = 0, 0
    out = {"family": fam, "detect_extra_ops": detect_extra_ops, "detect_extra_ns": detect_extra_ns}
    if fam == "csp":
        lg = Ledger()
        with lg.stage("recognise"):
            out["feat_generic"] = csp_features(obj, lg, groups=False)
        out["feat_generic_ops"], out["feat_generic_ns"] = lg.ops["recognise"], lg.ns["recognise"]
        lg2 = Ledger()
        with lg2.stage("recognise"):
            out["feat_group"] = csp_group_features(obj, lg2)
        out["feat_group_ops"], out["feat_group_ns"] = lg2.ops["recognise"], lg2.ns["recognise"]
    else:
        lg = Ledger()
        with lg.stage("recognise"):
            out["feat_generic"] = graph_features(obj, lg)
        out["feat_generic_ops"], out["feat_generic_ns"] = lg.ops["recognise"], lg.ns["recognise"]
        out["feat_group"], out["feat_group_ops"], out["feat_group_ns"] = [], 0, 0
    return out


def measure(cfg: dict, split: str, out: pathlib.Path) -> None:
    path = out / f"raw_{split}.jsonl"
    if path.exists():
        raise SystemExit(f"{path} already holds evidence; refusing to overwrite (write reruns to scratch/)")
    out.mkdir(parents=True, exist_ok=True)
    meta = {"config": cfg, "split": split, "started": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "python": platform.python_version(), "machine": platform.machine(),
            "commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
            "dirty": bool(subprocess.run(["git", "status", "--porcelain", "axiom", "experiments", "configs"], cwd=ROOT,
                                         capture_output=True, text=True).stdout.strip())}
    (out / f"meta_{split}.json").write_text(json.dumps(meta, indent=1))
    spl = cfg["splits"][split]
    raw = path.open("w")
    t0 = time.time()
    for st in cfg["strata"]:
        sizes = [s for grp in spl["size_groups"] for s in st[grp]]
        for size in sizes:
            group = next(g for g in spl["size_groups"] if size in st[g])
            for i in range(spl["per_cell"]):
                ci, r = make_instance(st, size, i, cfg["universe_tag"], spl["seed_split"])
                text = make_blind(r).text
                det = blind_detect_and_features(text)
                assert det["family"] == st["family"], (det["family"], st["name"])  # detection must be correct
                routes = {rn: run_route(rn, text, cfg["budget_ops"], cfg["timing_repeats"]) for rn in LIB[st["family"]]}
                parses = {res["ops"]["parse"] for res in routes.values() if res["status"] != "parse_fail"}
                assert len(parses) == 1, parses  # the parse is identical across routes, so it can be shared
                for rn, res in routes.items():
                    if res["status"] == "ok":
                        v = verify(r, res["answer"])
                        res["verdict"] = {"correct": v.correct, "status": v.status, "reason": v.reason}
                        res["self_check"] = res["answer"].get("self_check")
                        a = res["answer"]
                        res["answer_summary"] = {k: a[k] for k in ("sat", "reachable") if k in a}
                    res.pop("answer", None)
                truth = None
                for res in routes.values():
                    if res["status"] == "ok" and res["verdict"]["correct"] and res["verdict"]["status"] != "unverified":
                        s = res["answer_summary"]
                        truth = ("SAT" if s["sat"] else "UNSAT") if "sat" in s else (
                            ("YES" if s["reachable"] else "NO") if "reachable" in s else "PATH")
                        break
                rec = {"split": split, "stratum": st["name"], "family": st["family"], "size": size,
                       "size_group": group, "i": i, "encoding": r.encoding, "nvars": ci.structure["n"],
                       "truth": truth, **det, "routes": routes}
                raw.write(json.dumps(rec) + "\n")
            raw.flush()
            print(f"[{time.time() - t0:7.1f}s] {split} {st['name']} size={size} done", flush=True)
    raw.close()


# ---------------------------------------------------------------------------------------------------------------
# Arm composition

def answered(res) -> bool:
    return res["status"] == "ok" and res.get("self_check") != "FAIL"


def xp(res, metric) -> float:
    """Cost of a route excluding its parse (the parse is shared and charged once)."""
    if metric == "ns":
        return max(res["ns"] - res["ns_stages_last"]["parse"], 0)
    return res["total_ops"] - res["ops"]["parse"]


def shared(rec, metric) -> float:
    d = rec["routes"][f"{rec['family']}.direct"]
    if metric == "ops":
        return rec["detect_extra_ops"] + d["ops"]["parse"]
    if metric == "ns":
        return rec["detect_extra_ns"] + d["ns_stages_last"]["parse"]
    return 0.0  # ops_xparse: parse and detection excluded


def walk_cost(rec, order, metric):
    """Try routes in order; first answered wins; otherwise fall back to direct. Returns (cost, final route)."""
    R, direct = rec["routes"], f"{rec['family']}.direct"
    c = 0.0
    for rn in order:
        c += xp(R[rn], metric)
        if answered(R[rn]):
            return c, rn
    return c + xp(R[direct], metric), direct


def feat_cost(rec, metric, groups: bool) -> float:
    if metric == "ns":
        return rec["feat_generic_ns"] + (rec["feat_group_ns"] if groups else 0)
    return rec["feat_generic_ops"] + (rec["feat_group_ops"] if groups else 0)


def a2_cost(rec, metric) -> float:
    R, direct = rec["routes"], f"{rec['family']}.direct"
    best = None
    for rn, res in R.items():
        if answered(res) and res["verdict"]["correct"]:
            if metric == "ns":
                c = res["ns"] - res["ns_stages_last"]["recognise"]
            elif metric == "ops":
                c = res["total_ops"] - res["ops"]["recognise"]
            else:
                c = res["total_ops"] - res["ops"]["recognise"] - res["ops"]["parse"]
            best = c if best is None else min(best, c)
    if best is None:  # nothing answered (censored direct, no valid translation): cost of the censored direct run
        d = R[direct]
        best = d["ns"] if metric == "ns" else (d["total_ops"] - (d["ops"]["parse"] if metric == "ops_xparse" else 0))
    return best


def choice_target(rec, rn) -> float:
    """Training label: ops (excluding the shared parse) of choosing route rn first, with fallback to direct."""
    return walk_cost(rec, [] if rn.endswith(".direct") else [rn], "ops")[0]


def features_of(rec, groups: bool):
    return rec["feat_generic"] + (rec["feat_group"] if groups else [])


class Selector:
    def __init__(self, cfg, train_recs, groups: bool):
        self.groups = groups
        self.trees: dict = {}
        self.train_ops = 0
        hp = cfg["tree"]
        for fam, routes in LIB.items():
            rs = [r for r in train_recs if r["family"] == fam]
            X = [features_of(r, groups and fam == "csp") for r in rs]
            for rn in routes:
                y = [math.log(max(choice_target(r, rn), 1.0)) for r in rs]
                t = RegressionTree(hp["max_depth"], hp["min_leaf"]).fit(X, y)
                self.trees[rn] = t
                self.train_ops += t.train_ops

    def choose(self, rec):
        led = Ledger()
        x = features_of(rec, self.groups and rec["family"] == "csp")
        with led.stage("recognise"):
            preds = {rn: self.trees[rn].predict_one(x, led) for rn in LIB[rec["family"]]}
        led.tick(len(preds))  # argmin
        rn = min(preds, key=lambda k: (preds[k], k))
        return rn, led.ops["recognise"] + led.ops["solve"], led.ns["recognise"]


def best_static(train_recs):
    out = {}
    for fam, routes in LIB.items():
        rs = [r for r in train_recs if r["family"] == fam]
        nondirect = routes[1:]
        orders = [list(p) for k in range(len(nondirect) + 1) for p in itertools.permutations(nondirect, k)]
        scored = sorted(((statistics.fmean(walk_cost(r, o, "ops")[0] for r in rs), o) for o in orders),
                        key=lambda t: (t[0], len(t[1]), t[1]))
        out[fam] = scored[0][1]
    return out


def compose(rec, sel_full, sel_abl, static, metric):
    R, fam = rec["routes"], rec["family"]
    direct = f"{fam}.direct"
    base = shared(rec, metric)
    arms, final = {}, {}
    arms["A0b"], final["A0b"] = base + xp(R[direct], metric), direct
    arms["A2"], final["A2"] = a2_cost(rec, metric), None
    c, f = walk_cost(rec, A3S_ORDER[fam], metric); arms["A3s"], final["A3s"] = base + c, f
    c, f = walk_cost(rec, static[fam], metric); arms["S*"], final["S*"] = base + c, f
    for name, sel in (("M", sel_full), ("M-", sel_abl)):
        rn, mops, mns = sel.choose(rec)
        c, f = walk_cost(rec, [] if rn == direct else [rn], metric)
        extra = feat_cost(rec, metric, sel.groups) + (mns if metric == "ns" else mops)
        arms[name], final[name] = base + extra + c, f
        arms[name + "_overhead"] = extra
        arms[name + "_choice"] = rn
    return arms, final


# ---------------------------------------------------------------------------------------------------------------
# Statistics

def strat_boot(cells: dict, stat, reps: int, seed: int):
    """Bootstrap resampling instances within each cell (keeps the preregistered mixture fixed)."""
    rng = random.Random(seed)
    keys = sorted(cells)
    est = stat([x for k in keys for x in cells[k]])
    bs = []
    for _ in range(reps):
        sample = [cells[k][rng.randrange(len(cells[k]))] for k in keys for _ in range(len(cells[k]))]
        bs.append(stat(sample))
    bs.sort()
    return [round(est, 5), round(bs[int(0.025 * reps)], 5), round(bs[int(0.975 * reps) - 1], 5)]


def ratio_of_means(num, den):
    return lambda xs: sum(x[num] for x in xs) / max(sum(x[den] for x in xs), 1e-9)


def geo_ratio(num, den):
    return lambda xs: math.exp(statistics.fmean(math.log(max(x[num], 1) / max(x[den], 1)) for x in xs))


def analyse(cfg: dict, out: pathlib.Path) -> dict:
    train = [json.loads(l) for l in (out / "raw_train.jsonl").open()]
    test = [json.loads(l) for l in (out / "raw_test.jsonl").open()]
    encs = sorted({r["encoding"] for r in test})
    reps = cfg["bootstrap_reps"]
    rows: dict = {m: [] for m in METRICS}
    folds = {}
    for enc in encs:
        tr = [r for r in train if r["encoding"] != enc]
        sel_full, sel_abl = Selector(cfg, tr, True), Selector(cfg, tr, False)
        static = best_static(tr)
        folds[enc] = {"static": static, "train_ops_full": sel_full.train_ops, "train_ops_abl": sel_abl.train_ops,
                      "trees_full": {rn: t.describe(list(CSP_GENERIC + CSP_GROUP) if rn.startswith("csp") else list(GRAPH))
                                     for rn, t in sel_full.trees.items()}}
        for r in (x for x in test if x["encoding"] == enc):
            for m in METRICS:
                arms, final = compose(r, sel_full, sel_abl, static, m)
                row = {"stratum": r["stratum"], "size": r["size"], "size_group": r["size_group"],
                       "encoding": enc, "truth": r["truth"], **arms}
                for a, f in final.items():
                    if f is None:
                        continue
                    res = r["routes"][f]
                    row[a + "_answered"] = answered(res)
                    row[a + "_wrong"] = answered(res) and not res["verdict"]["correct"]
                    row[a + "_unverified"] = answered(res) and res["verdict"]["status"] == "unverified"
                rows[m].append(row)
    S = {"folds": folds, "n_test": len(test), "n_train": len(train)}
    # correctness and answer rates (metric-independent)
    rs = rows["ops"]
    S["answers"] = {a: {"answered": sum(r[a + "_answered"] for r in rs), "wrong": sum(r[a + "_wrong"] for r in rs),
                        "unverified": sum(r[a + "_unverified"] for r in rs)} for a in ("A0b", "A3s", "S*", "M", "M-")}
    S["choices"] = {}
    for r in rs:
        for a in ("M", "M-"):
            d = S["choices"].setdefault(a, {}).setdefault(r["stratum"], {})
            d[r[a + "_choice"]] = d.get(r[a + "_choice"], 0) + 1
    # pooled arithmetic ratios (primary) on several populations
    pops = {
        "all": lambda r: True,
        "all_minus_3sat": lambda r: r["stratum"] != "csp_3sat",
        "all_minus_tseitin_odd": lambda r: r["stratum"] != "tseitin_odd",  # amendment (post-pilot)
        "id_sizes": lambda r: r["size_group"] == "train_sizes",
        "large_sizes": lambda r: r["size_group"] == "large_sizes",
    }
    comps = [("M", "A0b"), ("M", "A2"), ("M", "S*"), ("M", "A3s"), ("M-", "M"), ("S*", "A0b"), ("A3s", "A0b"),
             ("A2", "A0b")]
    S["pooled"] = {}
    for pname, pf in pops.items():
        for m in METRICS:
            cells: dict = {}
            for r in rows[m]:
                if pf(r):
                    cells.setdefault((r["stratum"], r["size"]), []).append(r)
            for num, den in comps:
                S["pooled"].setdefault(pname, {}).setdefault(m, {})[f"{num}/{den}"] = strat_boot(
                    cells, ratio_of_means(num, den), reps, derive_seed("pooled", pname, m, num, den))
    # per stratum: arithmetic and geometric, by size group
    S["strata"] = {}
    for m in METRICS:
        by: dict = {}
        for r in rows[m]:
            by.setdefault((r["stratum"], r["size_group"]), {}).setdefault(r["size"], []).append(r)
            by.setdefault((r["stratum"], "all"), {}).setdefault(r["size"], []).append(r)
        for (s, g), cells in sorted(by.items()):
            d = S["strata"].setdefault(s, {}).setdefault(g, {}).setdefault(m, {"count": sum(map(len, cells.values()))})
            for num, den in comps:
                d[f"{num}/{den}_arith"] = strat_boot(cells, ratio_of_means(num, den), reps,
                                                     derive_seed("arith", s, g, m, num, den))
                d[f"{num}/{den}_geo"] = strat_boot(cells, geo_ratio(num, den), reps,
                                                   derive_seed("geo", s, g, m, num, den))
    # per (stratum, size) arithmetic, ops only, for the kill criterion
    S["cells_ops"] = {}
    cellmap: dict = {}
    for r in rows["ops"]:
        cellmap.setdefault((r["stratum"], r["size"]), []).append(r)
    for (s, n), rr in sorted(cellmap.items()):
        S["cells_ops"].setdefault(s, {})[n] = {
            a: strat_boot({0: rr}, ratio_of_means(a, "A0b"), reps, derive_seed("cell", s, n, a)) for a in ("A3s", "S*", "M", "M-")}
    # selector overhead fraction (features + model) / A0b, ops
    fr = sorted(r["M_overhead"] / max(r["A0b"], 1) for r in rows["ops"])
    S["selector_feature_overhead_frac"] = {"median": fr[len(fr) // 2], "p90": fr[int(0.9 * len(fr))], "max": fr[-1]}
    # discovery cost: labelling every route on every train instance, plus tree training
    label_ops = sum(res["total_ops"] for r in train for res in r["routes"].values())
    S["discovery"] = {"label_ops": label_ops, "tree_train_ops_mean_fold": statistics.fmean(
        f["train_ops_full"] for f in folds.values())}
    n = len(rows["ops"])
    for den in ("A0b", "S*", "A3s"):
        saving = (sum(r[den] for r in rows["ops"]) - sum(r["M"] for r in rows["ops"])) / n
        disc = label_ops + S["discovery"]["tree_train_ops_mean_fold"]
        S["discovery"][f"mean_saving_per_instance_vs_{den}"] = saving
        S["discovery"][f"break_even_N_vs_{den}"] = (disc / saving) if saving > 0 else None
    S["verdicts"] = verdicts(cfg, S)
    return S


def verdicts(cfg, S) -> dict:
    eps, tau = cfg["criteria"].get("epsilon"), cfg["criteria"].get("tau")
    P = S["pooled"]["all"]
    V = {}
    V["b_net_saving_all_accountings"] = all(P[m]["M/A0b"][2] < 1 for m in METRICS)
    V["a_near_oracle_ops"] = None if eps is None else P["ops"]["M/A2"][2] <= 1 + eps
    V["learning_beats_static_all_accountings"] = all(P[m]["M/S*"][2] < 1 for m in METRICS)
    V["b_net_saving_without_tseitin_odd"] = {m: S["pooled"]["all_minus_tseitin_odd"][m]["M/A0b"] for m in METRICS}
    V["static_beats_learning_all_accountings"] = all(P[m]["M/S*"][1] > 1 for m in METRICS)
    if tau is not None:
        harms = {s: d["all"]["ops"]["M/A0b_geo"][2] for s, d in S["strata"].items()}
        V["no_harm_tau"] = tau
        V["no_harm_violations"] = {s: u for s, u in harms.items() if u > 1 + tau}
        V["no_harm_violations_at_rule_tau"] = {s: u for s, u in harms.items() if u > 1 + cfg["criteria"]["tau_rule_value"]}
        vs_static = {s: d["all"]["ops"]["M/S*_geo"][2] for s, d in S["strata"].items()}
        V["no_harm_vs_static_violations"] = {s: u for s, u in vs_static.items() if u > 1 + tau}  # amendment
    V["wrong_answers_M"] = S["answers"]["M"]["wrong"]
    V["answer_rate_M_ge_A0b"] = S["answers"]["M"]["answered"] >= S["answers"]["A0b"]["answered"]
    # kill: every blind procedure >= direct on every (stratum, size) cell with CI excluding a saving
    V["falsified_within_scope"] = all(c[a][1] >= 1 for s in S["cells_ops"].values() for c in s.values()
                                      for a in ("A3s", "S*", "M", "M-"))
    return V


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=("measure", "analyse"))
    ap.add_argument("--config", required=True)
    ap.add_argument("--split")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cfg = json.loads(pathlib.Path(a.config).read_text())
    out = pathlib.Path(a.out)
    if a.phase == "measure":
        measure(cfg, a.split, out)
    else:
        S = analyse(cfg, out)
        (out / "summary.json").write_text(json.dumps(S, indent=1))
        print(json.dumps({"answers": S["answers"], "verdicts": S["verdicts"],
                          "pooled_all_ops": S["pooled"]["all"]["ops"]}, indent=1))


if __name__ == "__main__":
    main()
