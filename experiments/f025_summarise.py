import json, statistics as st
from collections import defaultdict
R = [json.loads(l) for l in open('results/F025/run.jsonl')]
key = lambda r: (r['domain'], r.get('grid', r.get('coupling')), r.get('n', ''), r['K'] if 'K' in r else 2, r['g'])
cells = defaultdict(lambda: {'real': None, 'fake': []})
for r in R:
    k = key(r)
    if r['kind'] == 'real': cells[k]['real'] = r
    else: cells[k]['fake'].append(r)
pool_fake = []; R4 = []
for k, c in cells.items():
    re, fk = c['real'], c['fake']
    fr = [f['rho'] for f in fk if f['rho'] is not None]
    pool_fake += fk
    p90 = sorted(fr)[int(0.9 * (len(fr) - 1))] if fr else None
    R4.append(re['rho'] is not None and p90 is not None and re['rho'] >= p90)
    print(k, 'real A,M,N', (re['A'], re['M'], re['N']), 'rho', None if re['rho'] is None else round(re['rho'], 3),
          '| fakes: M<N', sum(f['M'] < f['N'] for f in fk), '/', len(fk), 'A=M', sum(f['A'] == f['M'] for f in fk if f['M'] < f['N']),
          'mean rho', round(st.mean(fr), 3) if fr else None, 'p90', None if p90 is None else round(p90, 3), 'gap(A<N)', sum(f['A'] < f['N'] for f in fk))
pm = [f for f in pool_fake if f['M'] < f['N']]
print('POOLED fakes: M<N', len(pm), '/', len(pool_fake), '; A=M among them', sum(f['A'] == f['M'] for f in pm),
      '; mean rho', round(st.mean([f['rho'] for f in pm]), 3), '; R4 cells passing', sum(R4), '/', len(R4))
