"""E004 gate 2 (research/preregistrations/E004.md section 6), computed, not eyeballed.

  .venv/bin/python scripts/e004_gate2.py results/E004_pilot [guard_thr=0.5]

Checks: (a) every route answers on some instances and refuses on others; (b) every guard branch fires on at least
10% and at most 90% of instances (B1: Pse coverage >= thr; B2: XOR-shape fraction >= 0.2; B3: both branches of B2,
and within the XOR-shaped branch both B1 branches); (c) ground truth: no CONFLICT, no UNKNOWN, no bad
certificate/model. Prints per-family truth and per-route status counts. Exit code 0 only if every check passes."""
import json
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

od = Path(sys.argv[1])
thr = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
recs = [json.loads(x) for f in sorted(od.glob("raw_*.jsonl")) for x in f.read_text().splitlines()]
n = len(recs)
ANS = ("SAT", "UNSAT")
ok = True
print(f"instances: {n}")
fam_truth = defaultdict(Counter)
for r in recs:
    fam_truth[r["family"].split("-")[0]][r["truth"]] += 1
print("truth by family group:", {k: dict(v) for k, v in sorted(fam_truth.items())})
bad = [r for r in recs if r["truth"] in ("CONFLICT", "UNKNOWN") or any(x["status"] in ("BADCERT", "BADMODEL") for x in r["routes"].values())]
print(f"(c) truth problems: {len(bad)}")
ok &= not bad
print("(a) routes:")
for rt in recs[0]["routes"]:
    sts = Counter(r["routes"][rt]["status"] for r in recs)
    a = sum(v for k, v in sts.items() if k in ANS)
    cost = st.median(r["routes"][rt]["cpu_s"] for r in recs)
    by_fam = defaultdict(Counter)
    for r in recs:
        by_fam[r["family"].split("-")[0]]["ans" if r["routes"][rt]["status"] in ANS else "ref"] += 1
    passed = 0 < a < n
    ok &= passed
    print(f"  {rt:5s} answers {a}/{n}  statuses {dict(sts)}  median cpu {cost:.4f}s  {'PASS' if passed else 'FAIL'}  by family {dict((k, dict(v)) for k, v in sorted(by_fam.items()))}")
cov = [r["routes"]["pse"]["coverage"] for r in recs]
xs = [r["features"][5] >= 0.2 for r in recs]
b1 = sum(c >= thr for c in cov) / n
b2 = sum(xs) / n
inner = [c >= thr for c, x in zip(cov, xs) if x]
b3_inner = sum(inner) / len(inner) if inner else float("nan")
print("(b) guard branches (fraction taking the first branch):")
for name, f in (("B1 coverage>=thr", b1), ("B2 xor_shape>=0.2", b2), ("B3 inner (B1 within XOR-shaped)", b3_inner)):
    passed = 0.1 <= f <= 0.9
    ok &= passed
    print(f"  {name}: {f:.3f}  {'PASS' if passed else 'FAIL'}")
print("GATE 2:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
