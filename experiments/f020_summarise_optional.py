"""Summarise f020_optional r2 output against the preregistered r2 run (gap = N > A taken from r2.jsonl)."""
import json, sys
pre = {(r['i'], r['K'], r['loss']): r for r in map(json.loads, open('results/F020/r2.jsonl'))}
O = [json.loads(l) for l in open(sys.argv[1])]
for K in (2, 3):
    for loss in ('BY', 'WC'):
        rows = [o for o in O if o['K'] == K and o['loss'] == loss]
        gap = [o for o in rows if pre[(o['i'], K, loss)]['N'] > o['A']]
        tg = sum(pre[(o['i'], K, loss)]['N'] - o['A'] for o in gap)
        rem = [o for o in gap if o['opt_all'] > o['A']]
        pimpl = [o for o in gap if not o['has_b'] and o['opt_aa'] > o['A']]
        viol = sum(1 for o in rows if not (o['A'] <= o['opt_all'] <= min(pre[(o['i'], K, loss)][k] for k in ('N', 'V_a', 'V_aa', 'V_b', 'V_all'))))
        print(f"K={K} {loss}: instances {len(rows)}, gap {len(gap)}, optional-skip remainder>0 {len(rem)}, share {sum(o['opt_all']-o['A'] for o in rem)}/{tg}; "
              f"P_impl counterexamples under optional skip {len(pimpl)} {[(o['i'], o['mask']) for o in pimpl][:4]}; sandwich violations {viol}")
