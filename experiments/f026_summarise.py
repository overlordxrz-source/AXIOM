import json, statistics as st
from collections import defaultdict
R = [json.loads(l) for l in open('results/F026/run.jsonl')]
C = defaultdict(list)
for r in R: C[(r['domain'], r.get('grid', r.get('coupling')), r.get('n', ''), r['b'])].append(r)
cells = sorted({k[:3] for k in C})
for c in cells:
    line = []; bstar = None
    for b in (1, 2, 3, 5, 9):
        rs = C[c + (b,)]
        gr = sum(r['A'] < r['N'] for r in rs) / len(rs)
        gain = st.mean((r['N'] - r['A']) / r['N'] if r['N'] else 0 for r in rs)
        gm = [r for r in rs if r['M'] < r['N']]
        am = sum(r['A'] == r['M'] for r in gm) / len(gm) if gm else None
        if bstar is None and gr < .5: bstar = b
        line.append(f"b={b}: gap {gr:.2f} gain {gain:.3f} A=M {'-' if am is None else f'{am:.2f}'}")
    print(c, '| b* =', bstar, '|', '; '.join(line))
