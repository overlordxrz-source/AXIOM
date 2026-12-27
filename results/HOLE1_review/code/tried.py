import sys; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
D1 = J("code1"); st = J("stories"); I = sorted(IN if len(sys.argv) < 3 else ALL, key=lambda c: (C[c]["kind"], C[c]["version"], C[c]["draw"])); last = None
for c in I:
    k, v, d = C[c]["kind"], C[c]["version"], C[c]["draw"]
    if sys.argv[1] != "all" and k not in sys.argv[1].split(","): continue
    if (k, v) != last: print(f"\n##### {k} | {v}: {st[k]['rules'][v]}"); last = (k, v)
    print(f" case {c} draw {d}")
    for n in range(1, 7):
        x = D1.get(f"list {d} {k} {n}")
        if x: print(f"   {n}. [{x['status'][:4]} {('%+.1f%%' % (100*(val(x, 0)/true(k, v, 'observed')-1))) if val(x, 0) is not None else '-'}] {x['text'][:300]}" + (f" <<open: {x['missing'][:200]}>>" if x["status"] != "PROGRAM" else ""))
