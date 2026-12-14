"""E003 — partial structural translation under controlled corruption (H1-R3).
Preregistration: research/preregistrations/E003.md, registry id "E003" (with amendments).

measure: for each instance, run every internal route (ops exact; CPU median of up to 3 repeats when cheap), the
         CryptoMiniSat configurations (CPU + counters), charged surface features (for the learned stage), and
         ground truth (model check for SAT; certificates; CMS X2 for uncertified UNSAT).
analyse: compose arms, bootstrap CIs, per-cell and pooled-stratum criteria, crossover table, learned stage.

Usage:
  .venv/bin/python experiments/e003_partial_translation.py measure --config configs/e003.json --split test --out results/E003
  .venv/bin/python experiments/e003_partial_translation.py analyse --config configs/e003.json --out results/E003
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
sys.path.insert(0, str(ROOT / "experiments"))

from e001_translation_savings import run_route  # noqa: E402

from axiom.baselines.external import run_cms  # noqa: E402
from axiom.costs import Ledger, NullLedger  # noqa: E402
from axiom.representations import csp_text  # noqa: E402
from axiom.selection.features import CSP_GENERIC, csp_features  # noqa: E402
from axiom.selection.tree import RegressionTree  # noqa: E402
from axiom.solvers.sat import lit_code  # noqa: E402
from axiom.solvers.xor_partial import recover_partial  # noqa: E402
from axiom.universe import csp  # noqa: E402
from axiom.universe.core import derive_seed, instance_seed, make_blind  # noqa: E402
from axiom.verifiers.oracle import verify  # noqa: E402

ROUTES = ["csp.direct", "csp.xor_gauss", "csp.xor_first", "csp.partial_enum", "csp.partial_dpllx"]
NAMES = {"csp.direct": "R0", "csp.xor_gauss": "R1", "csp.xor_first": "R2", "csp.partial_enum": "R3c",
         "csp.partial_dpllx": "R3b"}
METRICS = ("ops", "ops_xparse", "ns")


def levels(family: str, V: int) -> list[int]:
    c = lambda x: int(math.ceil(x))  # noqa: E731
    if family in ("flip", "xswap"):
        raw = [0, 1, 2, 4, 8, c(V / 4), c(V / 2), V] if family == "flip" else [1, 2, 4, 8, c(V / 4), c(V / 2), V]
    else:  # remainder; r = 0 is the intact formula, already in "flip" g = 0 (amendment A2: no duplicate cells)
        raw = [c(V / 8), c(V / 4), c(V / 2), V]
    return sorted({x for x in raw if x <= V})


def train_levels(family: str, V: int) -> set[int]:
    c = lambda x: int(math.ceil(x))  # noqa: E731
    if family in ("flip", "xswap"):
        return {x for x in (0, 2, 8, c(V / 2)) if x <= V}
    return {c(V / 8), c(V / 2)}


def make(family, parity, V, lvl, seed):
    if family == "remainder":
        return csp.generate_xor_remainder(V, seed, parity, lvl)
    return csp.generate_tseitin_corrupt(V, seed, parity, family, lvl)


def timed_route(name, text, budget):
    res = run_route(name, text, budget, 1)
    if res["status"] == "ok" and res["total_ops"] < 200_000:
        res = run_route(name, text, budget, 3)
    return res


def measure(cfg, split, out: pathlib.Path):
    path = out / f"raw_{split}.jsonl"
    if path.exists():
        raise SystemExit(f"{path} already holds evidence; refusing to overwrite")
    out.mkdir(parents=True, exist_ok=True)
    meta = {"config": cfg, "split": split, "started": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "python": platform.python_version(),
            "commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
            "dirty": bool(subprocess.run(["git", "status", "--porcelain", "axiom", "experiments", "configs"], cwd=ROOT,
                                         capture_output=True, text=True).stdout.strip()),
            "cms": subprocess.run(["cryptominisat5", "--version"], capture_output=True, text=True).stdout.splitlines()[-1:]}
    (out / f"meta_{split}.json").write_text(json.dumps(meta, indent=1))
    spl = cfg["splits"][split]
    raw = path.open("w")
    t0 = time.time()
    for family in cfg["families"]:
        for parity in cfg["parities"]:
            for V in cfg["V"]:
                lv = levels(family, V)
                if spl.get("train_levels_only"):
                    lv = [x for x in lv if x in train_levels(family, V)]
                for lvl in lv:
                    for i in range(spl["per_cell"]):
                        seed = instance_seed(cfg["universe_tag"], spl["seed_split"], family, parity, V * 1000 + lvl, i)
                        ci = make(family, parity, V, lvl, seed)
                        r = csp_text.render(ci, csp_text.ENCODINGS[i % 3], derive_seed(seed, "render"))
                        text = make_blind(r).text
                        sc = csp_text.detect_and_parse(text, NullLedger())[1]
                        codes = [[lit_code(v, b) for v, b in c] for c in sc.clauses]
                        n = len(sc.names)
                        eqs, residual, stats = recover_partial(n, codes, NullLedger())
                        stats["interface_vars"] = len({l >> 1 for c in residual for l in c})
                        lg = Ledger()
                        with lg.stage("recognise"):
                            feats = csp_features(sc, lg, groups=False)
                        routes = {rn: timed_route(rn, text, cfg["budget_ops"]) for rn in ROUTES}
                        cms = {cf: run_cms(n, codes, cf, cfg["cms_maxtime"]) for cf in cfg["cms_configs"]}
                        # ground truth
                        sat_models = []
                        for rn, res in routes.items():
                            if res["status"] == "ok":
                                v = verify(r, res["answer"])
                                res["verdict"] = {"correct": v.correct, "status": v.status, "reason": v.reason}
                                res["self_check"] = res["answer"].get("self_check")
                                res["sat"] = res["answer"]["sat"]
                                if res["sat"] and v.correct:
                                    sat_models.append(rn)
                            res.pop("answer", None)
                        cms_truth = None
                        for cf, cr in cms.items():
                            if cr["status"] == "SAT":
                                ok = all(any(cr["model"][l >> 1] == (not (l & 1)) for l in c) for c in codes)
                                cr["model_ok"] = ok
                                if ok:
                                    sat_models.append(cf)
                            cr.pop("model", None)
                        x2 = cms.get("X2", {}).get("status")
                        if sat_models:
                            truth, src = "SAT", "model:" + sat_models[0]
                        elif x2 == "UNSAT":
                            truth, src = "UNSAT", "cms-X2"
                        elif any(res["status"] == "ok" and not res["sat"] and res["verdict"]["status"] == "certified"
                                 and res["verdict"]["correct"] for res in routes.values()):
                            truth, src = "UNSAT", "certificate"
                        else:
                            truth, src = None, "unverified"
                        # final correctness of every answered route against the truth
                        for res in routes.values():
                            if res["status"] == "ok":
                                if res["sat"]:
                                    res["correct"] = res["verdict"]["correct"]  # exact model check
                                else:
                                    res["correct"] = (truth == "UNSAT") if truth else None
                        for cr in cms.values():
                            if cr["status"] in ("SAT", "UNSAT"):
                                cr["correct"] = (cr["status"] == truth) if truth else None
                                if cr["status"] == "SAT":
                                    cr["correct"] = cr.get("model_ok", False)
                        rec = {"split": split, "family": family, "parity": parity, "V": V, "level": lvl, "i": i,
                               "encoding": r.encoding, "nvars": n, "truth": truth, "truth_src": src, "stats": stats,
                               "feat": feats, "feat_ops": lg.ops["recognise"], "feat_ns": lg.ns["recognise"],
                               "routes": routes, "cms": cms}
                        raw.write(json.dumps(rec) + "\n")
                    raw.flush()
                print(f"[{time.time() - t0:7.1f}s] {split} {family} {parity} V={V} done", flush=True)
    raw.close()


# ---------------------------------------------------------------------------------------------------------------
# Arm composition

def answered(res):
    return res["status"] == "ok" and res.get("self_check") != "FAIL"


def m_of(res, metric):
    if metric == "ns":
        return res["ns"]
    if metric == "ops":
        return res["total_ops"]
    return res["total_ops"] - res["ops"]["parse"]


def arms(rec, metric, T):
    R = rec["routes"]
    d = R["csp.direct"]
    A = {"R0": m_of(d, metric)}
    for rn in ("csp.xor_gauss", "csp.xor_first", "csp.partial_enum"):
        res = R[rn]
        A[NAMES[rn]] = m_of(res, metric) if answered(res) else m_of(res, metric) + A["R0"]  # refusal + fallback
    A["R3b"] = m_of(R["csp.partial_dpllx"], metric)
    # R4 adaptive rule (thresholds T from the pilot; composed offline from measured stage costs)
    st = rec["stats"]
    dec = R["csp.partial_dpllx"]
    dec_cost = (dec["ops"]["decompose"] if metric != "ns" else dec["ns_stages_last"]["decompose"])
    # fraction of constraints left as CNF: residual clauses / (residual clauses + XOR equations)  (amendment A2;
    # the pilot code divided by a missing field, which made the R3b branch unreachable)
    frac = st["residual_clauses"] / max(st["residual_clauses"] + st["equations"], 1)
    if st["interface_vars"] <= T["iface_max"]:
        A["R4"], A["R4_choice"] = A["R3c"], "R3c"
    elif frac <= T["residual_frac_max"]:
        A["R4"], A["R4_choice"] = A["R3b"], "R3b"
    else:
        A["R4"], A["R4_choice"] = A["R0"] + dec_cost, "R0"
    # oracle over internal routes (recognition free reference): cheapest answered, correct route
    cands = [m_of(res, metric) - (res["ops"]["recognise"] + res["ops"]["decompose"] if metric != "ns" else
                                  res["ns_stages_last"]["recognise"] + res["ns_stages_last"]["decompose"])
             for res in R.values() if answered(res) and res.get("correct")]
    A["ORA"] = min(cands) if cands else A["R0"]
    A["minR0R1"] = min(A["R0"], A["R1"])  # per-instance min (reported only; the criterion uses arm-level means)
    A["answered"] = {k: answered(R[rn]) for rn, k in NAMES.items()}
    return A


def strat_boot(cells, stat, reps, seed):
    rng = random.Random(seed)
    keys = sorted(cells)
    est = stat([x for k in keys for x in cells[k]])
    bs = []
    for _ in range(reps):
        bs.append(stat([cells[k][rng.randrange(len(cells[k]))] for k in keys for _ in range(len(cells[k]))]))
    bs.sort()
    return [round(est, 5), round(bs[int(0.025 * reps)], 5), round(bs[int(0.975 * reps) - 1], 5)]


def rom(num, den):
    return lambda xs: sum(x[num] for x in xs) / max(sum(x[den] for x in xs), 1e-9)


def analyse(cfg, out: pathlib.Path) -> dict:
    test = [json.loads(l) for l in (out / "raw_test.jsonl").open()]
    T = cfg["R4_thresholds"]
    reps = cfg["bootstrap_reps"]
    S = {"n_test": len(test)}
    # correctness
    corr = {}
    for rec in test:
        for rn, res in rec["routes"].items():
            c = corr.setdefault(NAMES[rn], {})
            key = res["status"] if res["status"] != "ok" else (
                "correct" if res.get("correct") else ("unverified" if res.get("correct") is None else "WRONG"))
            c[key] = c.get(key, 0) + 1
        for cf, cr in rec["cms"].items():
            c = corr.setdefault(cf, {})
            key = cr["status"] if cr["status"] not in ("SAT", "UNSAT") else (
                "correct" if cr.get("correct") else ("unverified" if cr.get("correct") is None else "WRONG"))
            c[key] = c.get(key, 0) + 1
    S["correctness"] = corr
    S["truth"] = {}
    for rec in test:
        k = f"{rec['family']}|{rec['parity']}"
        d = S["truth"].setdefault(k, {})
        d[str(rec["truth"])] = d.get(str(rec["truth"]), 0) + 1
    rows = {m: [] for m in METRICS}
    for rec in test:
        for m in METRICS:
            a = arms(rec, m, T)
            a.update({"family": rec["family"], "parity": rec["parity"], "V": rec["V"], "level": rec["level"]})
            rows[m].append(a)
    S["R4_choices"] = {}
    for a in rows["ops"]:
        d = S["R4_choices"].setdefault(f"{a['family']}|{a['parity']}", {})
        d[a["R4_choice"]] = d.get(a["R4_choice"], 0) + 1
    # per cell and per pooled stratum (family, parity, level class), arithmetic ratio of means
    arms_cmp = ["R1", "R2", "R3c", "R3b", "R4", "ORA"]
    S["cells"] = {}
    for m in METRICS:
        cells = {}
        for a in rows[m]:
            cells.setdefault((a["family"], a["parity"], a["V"], a["level"]), []).append(a)
        for key, xs in sorted(cells.items()):
            d = S["cells"].setdefault("|".join(map(str, key)), {})
            d.setdefault(m, {})
            for arm in arms_cmp:
                d[m][f"{arm}/R0"] = strat_boot({0: xs}, rom(arm, "R0"), reps, derive_seed("c", key, m, arm))
                d[m][f"{arm}/R1"] = strat_boot({0: xs}, rom(arm, "R1"), reps, derive_seed("c1", key, m, arm))
            d[m]["R0_mean"] = statistics.fmean(x["R0"] for x in xs)
            d[m]["count"] = len(xs)
    # pooled strata over V: level class = level relative to V (absolute g, V/4, V/2, V tags)
    def lclass(a):
        V, g = a["V"], a["level"]
        c = lambda x: int(math.ceil(x))  # noqa: E731
        if a["family"] == "remainder":
            return {c(V / 8): "V/8", c(V / 4): "V/4", c(V / 2): "V/2", V: "V"}.get(g, str(g))
        tags = {V: "V", c(V / 2): "V/2", c(V / 4): "V/4"}
        return str(g) if g in (0, 1, 2, 4, 8) else tags.get(g, str(g))
    def lclass_key(ck):
        fam, par, V, g = ck.split("|")
        return lclass({"family": fam, "V": int(V), "level": int(g)})
    S["strata"] = {}
    for m in METRICS:
        cells = {}
        for a in rows[m]:
            cells.setdefault((a["family"], a["parity"], lclass(a)), {}).setdefault(a["V"], []).append(a)
        for key, cs in sorted(cells.items()):
            d = S["strata"].setdefault("|".join(key), {}).setdefault(m, {})
            for arm in arms_cmp:
                d[f"{arm}/R0"] = strat_boot(cs, rom(arm, "R0"), reps, derive_seed("s", key, m, arm))
                d[f"{arm}/R1"] = strat_boot(cs, rom(arm, "R1"), reps, derive_seed("s1", key, m, arm))
    # criterion: a partial/hybrid route beats both R0 and R1 (arm means) in a pooled stratum with g >= 1,
    # under all three accountings, CI excluding 1, AND in at least one cell of that stratum (amendment A2)
    wins = []
    for key, d in S["strata"].items():
        fam, par, lc = key.split("|")
        if fam != "remainder" and lc == "0":
            continue
        for arm in ("R3c", "R3b", "R4"):
            if not all(d[m][f"{arm}/R0"][2] < 1 and d[m][f"{arm}/R1"][2] < 1 for m in METRICS):
                continue
            cell_ok = [ck for ck, cd in S["cells"].items()
                       if ck.split("|")[:2] == [fam, par] and lclass_key(ck) == lc
                       and all(cd[m][f"{arm}/R0"][2] < 1 and cd[m][f"{arm}/R1"][2] < 1 for m in METRICS)]
            if cell_ok:
                wins.append(f"{key}:{arm}")
    S["H1R3_winning_strata"] = wins
    # CMS: CPU and conflicts per stratum (median), X1/X1f vs X2
    S["cms"] = {}
    for rec in test:
        key = f"{rec['family']}|{rec['parity']}|{rec['V']}|{rec['level']}"
        d = S["cms"].setdefault(key, {})
        for cf, cr in rec["cms"].items():
            d.setdefault(cf, {"cpu": [], "conflicts": [], "status": []})
            d[cf]["cpu"].append(cr["cpu_s"])
            d[cf]["conflicts"].append(cr.get("conflicts"))
            d[cf]["status"].append(cr["status"])
    for key, d in S["cms"].items():
        for cf, v in d.items():
            d[cf] = {"cpu_median": statistics.median(v["cpu"]),
                     "conflicts_median": statistics.median([x for x in v["conflicts"] if x is not None] or [0]),
                     "timeouts": sum(s == "TIMEOUT" for s in v["status"]), "n": len(v["status"])}
    # censoring share (REVIEW_002 lesson): fraction of each arm's ops sum from budget-censored route runs
    tot = {k: 0 for k in ("R0", "R3b")}
    cen = {k: 0 for k in ("R0", "R3b")}
    for rec in test:
        for rn, k in (("csp.direct", "R0"), ("csp.partial_dpllx", "R3b")):
            res = rec["routes"][rn]
            tot[k] += res["total_ops"]
            cen[k] += res["total_ops"] if res["status"] == "budget" else 0
    S["censored_share_ops"] = {k: cen[k] / max(tot[k], 1) for k in tot}
    S["censored_counts"] = {NAMES[rn]: sum(rec["routes"][rn]["status"] == "budget" for rec in test) for rn in ROUTES}
    if (out / "raw_train.jsonl").exists():
        S["learned"] = learned_stage(cfg, out, test, T, "raw")
        S["learned_log_target"] = learned_stage(cfg, out, test, T, "log")
    return S


def choice_cost(rec, arm, metric, T):
    return arms(rec, metric, T)[arm]


def learned_stage(cfg, out, test, T, target="raw"):
    """target "raw": trees regress raw ops (leaf = arithmetic mean, aligned with the primary statistic; PRIMARY,
    amendment A2). target "log": trees regress log ops (as in E002; SECONDARY)."""
    train = [json.loads(l) for l in (out / "raw_train.jsonl").open()]
    cands = ["R0", "R1", "R3c", "R3b"]
    trees = {}
    for arm in cands:
        y = [(math.log(max(choice_cost(r, arm, "ops", T), 1)) if target == "log" else choice_cost(r, arm, "ops", T))
             for r in train]
        trees[arm] = RegressionTree(cfg["tree"]["max_depth"], cfg["tree"]["min_leaf"]).fit([r["feat"] for r in train], y)
    static = min(cands, key=lambda a: statistics.fmean(choice_cost(r, a, "ops", T) for r in train))
    held = [r for r in test if r["level"] not in train_levels(r["family"], r["V"])]
    res = {"static_choice": static, "n_train": len(train), "n_heldout": len(held), "choices": {}}
    for m in METRICS:
        rows = []
        for r in held:
            led = Ledger()
            with led.stage("recognise"):
                preds = {a: trees[a].predict_one(r["feat"], led) for a in cands}
            ch = min(preds, key=lambda a: (preds[a], a))
            res["choices"][ch] = res["choices"].get(ch, 0) + (1 if m == "ops" else 0)
            fc = (r["feat_ns"] + led.ns["recognise"]) if m == "ns" else (r["feat_ops"] + led.ops["recognise"])
            a = arms(r, m, T)
            rows.append({"L": a[ch] + fc, "Lfree": a[ch], "S": a[static], "R0": a["R0"], "R4": a["R4"],
                         "ORA": a["ORA"], "cell": (r["family"], r["parity"], r["V"], r["level"])})
        cells = {}
        for x in rows:
            cells.setdefault(x["cell"], []).append(x)
        res[m] = {f"{a}/{b}": strat_boot(cells, rom(a, b), cfg["bootstrap_reps"], derive_seed("L", m, a, b))
                  for a, b in (("L", "S"), ("Lfree", "S"), ("L", "R0"), ("L", "R4"), ("S", "R0"), ("L", "ORA"))}
    res["P8_learned_beats_static_ops"] = res["ops"]["L/S"][2] < 1
    res["P8_all_accountings"] = all(res[m]["L/S"][2] < 1 for m in METRICS)
    return res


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
        print(json.dumps({"correctness": S["correctness"], "wins": S["H1R3_winning_strata"],
                          "censored": S["censored_counts"], "learned_P8": (S.get("learned") or {}).get("P8_all_accountings"),
                          "learned_log_P8": (S.get("learned_log_target") or {}).get("P8_all_accountings")},
                         indent=1))


if __name__ == "__main__":
    main()
