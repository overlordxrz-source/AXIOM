"""Print compact markdown tables from results/E001/summary.json (read-only)."""
import json
import pathlib
import sys

p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "results/E001/summary.json")
S = json.loads(p.read_text())


def f(x):
    return f"{x[0]:.2f} [{x[1]:.2f}, {x[2]:.2f}]"


print("## Correctness by route\n")
print("| route | answered | correct | wrong | unverified | refused (n/a) | budget | foreign-parse fail | crash |")
print("|---|---|---|---|---|---|---|---|---|")
for rn, c in S["correctness"].items():
    print(f"| {rn} | {c['ok']} | {c['correct']} | {c['wrong']} | {c['unverified']} | {c['not_applicable']} | {c['budget']} | {c['parse_fail']} | {c['error']} |")
for sname, subs in S["strata"].items():
    for sub, rows in subs.items():
        print(f"\n## {sname} — {sub}\n")
        print("| n | count | A1/A0 ops | A1/A0 ops ex-parse | A1/A0 CPU | A3/A0 ops | A3s/A0 ops | A2/A0 ops | transl. wins | censored d/t | median A0 ops |")
        print("|---|---|---|---|---|---|---|---|---|---|---|")
        for n, r in sorted(rows.items(), key=lambda kv: int(kv[0])):
            print(f"| {n} | {r['count']} | {f(r['A1/A0_ops'])} | {f(r['A1/A0_ops_xparse'])} | {f(r['A1/A0_ns'])} | "
                  f"{f(r['A3/A0_ops'])} | {f(r['A3s/A0_ops'])} | {f(r['A2/A0_ops'])} | {r['trans_wins_frac']:.2f} | "
                  f"{r['censored_direct']}/{r['censored_trans']} | {r['A0_median_ops']:.0f} |")
