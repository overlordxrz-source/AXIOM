"""Compare the registered table-entry counts and summarize busy-host timings."""
import json
from pathlib import Path
from statistics import median

rows = list(map(json.loads, (Path(__file__).resolve().parents[1]/'results/D003/run.jsonl').read_text().splitlines()))
if [r['seed'] for r in rows] != list(range(10300, 10312)) or not all(
        r['identical'] and r['controls'] == 3 and r['gates'] == 251 and sum(r['histogram']) == 256 for r in rows):
    raise ValueError('failed completeness or controls')
law = 2*49 + 4*343 + 7*(252-8)
leaf = 3*5040*3
print('L, D lower bound', law, leaf)
for n in (1, 13, 14, 256):
    print('N, T, L, D lower bound', n, 251*n, law+15*n, leaf+15*n)
for clock in (0, 1):
    print(('cpu','wall')[clock], 'median of per-seed medians in us: setup, one, batch, setup+batch')
    for arm in 'STLDN':
        a = [r['times'][arm] for r in rows]
        print(arm, [round(median(median(sum(rep[j][clock] for j in ids) for rep in runs)
                                for runs in a)/1000, 3) for ids in ([0], [1], [2], [0,2])])
def one(row, arm):
    return median(t[0][0]+t[1][0] for t in row['times'][arm])
print('D one-off CPU above T', sum(one(r,'D') > one(r,'T') for r in rows))
print('distinct outputs', [sum(bool(c) for c in r['histogram']) for r in rows])
