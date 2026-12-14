"""E001b — positive control: CNF -> GF(2) translation on Tseitin parity formulas.

Same harness and arms as E001 (see e001_translation_savings.py); translation route = csp.xor_gauss.
Usage: .venv/bin/python experiments/e001b_parity_control.py --config configs/e001b.json --out results/E001b
"""
from __future__ import annotations

import argparse
import json
import pathlib
import platform
import statistics
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from e001_translation_savings import bootstrap_geo_ratio, run_route  # noqa: E402

from axiom.representations import csp_text  # noqa: E402
from axiom.universe import csp  # noqa: E402
from axiom.universe.core import derive_seed, instance_seed, make_blind  # noqa: E402
from axiom.verifiers.oracle import verify  # noqa: E402

DIRECT, TRANS = "csp.direct", "csp.xor_gauss"


def evaluate(cfg, out: pathlib.Path) -> None:
    raw = (out / "raw.jsonl").open("w")
    t0 = time.time()
    for st in cfg["strata"]:
        for V in st["sizes"]:
            for i in range(cfg["per_cell"]):
                seed = instance_seed(cfg["universe_tag"], "e001b", "csp", st["name"], V, i)
                ci = csp.generate_tseitin(V, seed, st["parity"], st["broken"])
                r = csp_text.render(ci, csp_text.ENCODINGS[i % 3], derive_seed(seed, "render"))
                text = make_blind(r).text
                routes = {DIRECT: run_route(DIRECT, text, cfg["budget_ops"], cfg["timing_repeats"]),
                          TRANS: run_route(TRANS, text, cfg["budget_ops"], cfg["timing_repeats"])}
                walk = []
                for rn in cfg["blind_library"]:
                    res = routes.get(rn) or run_route(rn, text, cfg["budget_ops"], 1)
                    routes.setdefault(rn, res)
                    walk.append(rn)
                    if res["status"] in ("ok",) and (res["answer"] or {}).get("self_check") != "FAIL":
                        break
                    if res["status"] == "budget":
                        break  # a censored attempt ends the walk (no answer within budget)
                for rn, res in routes.items():
                    if res["status"] == "ok":
                        v = verify(r, res["answer"])
                        res["verdict"] = {"correct": v.correct, "status": v.status, "reason": v.reason}
                        res["answer_summary"] = {k: res["answer"][k] for k in ("sat", "self_check")}
                    res.pop("answer", None)
                truth = None if st["broken"] else ("UNSAT" if st["parity"] == "odd" else "SAT")
                raw.write(json.dumps({"stratum": st["name"], "n": V, "i": i, "encoding": r.encoding,
                                      "nvars": ci.structure["n"], "truth": truth, "blind_walk": walk,
                                      "routes": routes}) + "\n")
            raw.flush()
            print(f"[{time.time() - t0:7.1f}s] {st['name']} V={V} done", flush=True)
    raw.close()


def costs(rec, metric):
    R = rec["routes"]
    m = (lambda x: x["total_ops"]) if metric == "ops" else (lambda x: x["ns"])  # noqa: E731
    pm = (lambda x: x["ops"]["parse"]) if metric == "ops" else (lambda x: x["ns_stages_last"]["parse"])  # noqa: E731
    d, t = R[DIRECT], R[TRANS]
    A0 = m(d)
    A1 = m(t) if t["status"] == "ok" else m(t) + A0
    valid = t["status"] == "ok" and t["verdict"]["correct"]
    rc = t["ops"]["recognise"] if metric == "ops" else t["ns_stages_last"]["recognise"]
    A2 = min(A0, m(t) - rc) if valid else A0
    A3 = sum(m(R[rn]) for rn in rec["blind_walk"])
    fam_seen, A3s = set(), 0
    for rn in rec["blind_walk"]:
        f = rn.split(".")[0]
        A3s += m(R[rn]) - (pm(R[rn]) if f in fam_seen else 0)
        fam_seen.add(f)
    return {"A0": A0, "A1": A1, "A2": A2, "A3": A3, "A3s": A3s, "cens": d["status"] == "budget"}


def analyse(out: pathlib.Path, cfg) -> dict:
    recs = [json.loads(l) for l in (out / "raw.jsonl").open()]
    S = {"correctness": {}, "strata": {}}
    for rec in recs:
        for rn, res in rec["routes"].items():
            c = S["correctness"].setdefault(rn, {})
            key = res["status"] if res["status"] != "ok" else (
                "unverified" if res["verdict"]["status"] == "unverified" else
                ("correct_" + res["verdict"]["status"]) if res["verdict"]["correct"] else "WRONG")
            c[key] = c.get(key, 0) + 1
            if rn == TRANS and res["status"] == "ok" and res["answer_summary"]["sat"] is False:
                S.setdefault("trans_unsat_cert_status", {}).setdefault(res["verdict"]["status"], 0)
                S["trans_unsat_cert_status"][res["verdict"]["status"]] += 1
    groups: dict = {}
    for rec in recs:
        groups.setdefault((rec["stratum"], rec["n"]), []).append(rec)
    for (s, V), rs in sorted(groups.items()):
        row = {"count": len(rs), "nvars": rs[0]["nvars"]}
        for metric in ("ops", "ns"):
            cs = [costs(r, metric) for r in rs]
            base = [max(c["A0"], 1) for c in cs]
            for arm in ("A1", "A2", "A3", "A3s"):
                e, lo, hi = bootstrap_geo_ratio([max(c[arm], 1) for c in cs], base, cfg["bootstrap_reps"],
                                                derive_seed(s, V, arm, metric))
                row[f"{arm}/A0_{metric}"] = [round(e, 5), round(lo, 5), round(hi, 5)]
            row[f"A0_median_{metric}"] = statistics.median(c["A0"] for c in cs)
            row[f"A1_median_{metric}"] = statistics.median(c["A1"] for c in cs)
        row["censored_direct"] = sum(c["cens"] for c in (costs(r, "ops") for r in rs))
        S["strata"].setdefault(s, {})[V] = row
    return S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(ROOT / "configs" / "e001b.json"))
    ap.add_argument("--out", default=str(ROOT / "results" / "E001b"))
    ap.add_argument("--analyse-only", action="store_true")
    a = ap.parse_args()
    cfg = json.loads(pathlib.Path(a.config).read_text())
    out = pathlib.Path(a.out)
    if not a.analyse_only:
        if (out / "raw.jsonl").exists():
            raise SystemExit(f"{out} already holds evidence; refusing to overwrite")
        out.mkdir(parents=True, exist_ok=True)
        meta = {"config": cfg, "started": time.strftime("%Y-%m-%dT%H:%M:%S"), "python": platform.python_version(),
                "commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                         text=True).stdout.strip(),
                "dirty": bool(subprocess.run(["git", "status", "--porcelain", "axiom", "experiments", "configs"],
                                             cwd=ROOT, capture_output=True, text=True).stdout.strip())}
        (out / "meta.json").write_text(json.dumps(meta, indent=1))
        evaluate(cfg, out)
    S = analyse(out, cfg)
    (out / "summary.json").write_text(json.dumps(S, indent=1))
    print(json.dumps(S["correctness"], indent=1), json.dumps(S.get("trans_unsat_cert_status")))


if __name__ == "__main__":
    main()
