"""Print compact markdown tables from results/E001b/summary.json (read-only)."""
import json
import pathlib
import sys

S = json.loads(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "results/E001b/summary.json").read_text())
f = lambda x: f"{x[0]:.3g} [{x[1]:.3g}, {x[2]:.3g}]"  # noqa: E731
print("## Route outcomes\n")
for rn, c in S["correctness"].items():
    print(f"- {rn}: {c}")
print(f"- GF(2) UNSAT answers by verdict status: {S.get('trans_unsat_cert_status')}")
for s, rows in S["strata"].items():
    print(f"\n## {s}\n")
    print("| V | vars | A1/A0 ops | A1/A0 CPU | A3/A0 ops | A3s/A0 ops | A2/A0 ops | censored direct | median A0 ops | median A1 ops |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for V, r in sorted(rows.items(), key=lambda kv: int(kv[0])):
        print(f"| {V} | {r['nvars']} | {f(r['A1/A0_ops'])} | {f(r['A1/A0_ns'])} | {f(r['A3/A0_ops'])} | "
              f"{f(r['A3s/A0_ops'])} | {f(r['A2/A0_ops'])} | {r['censored_direct']}/{r['count']} | "
              f"{r['A0_median_ops']:.0f} | {r['A1_median_ops']:.0f} |")
