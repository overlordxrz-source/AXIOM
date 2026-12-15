from pathlib import Path
from statistics import median
from collections import Counter
import json

rows = list(map(json.loads,(Path(__file__).resolve().parents[1]/'results/D005/run.jsonl').read_text().splitlines()))
if [(r['seed'],r['regime']) for r in rows] != [(s,g) for s in range(11400,11448) for g in range(2)]:
    raise ValueError('incomplete or duplicate grid')


def cost(r, a, n=256):
    plan = r['results'][a]
    return plan['setup'] + n*plan['gates']


def winners(r):
    best = min(cost(r,a) for a in 'BHMC')
    return ''.join(a for a in 'BHMC' if cost(r,a)==best)


for i in range(2):
    for group in [-1,0,1,2,3,4,5]:
        subset = [r for r in rows if r['regime']==i and
                  (r['seed']<11432 if group==-1 else (r['seed']-11400)//8==group)]
        print('regime',i,'group',group,'repeats',median(r['repeats'] for r in subset),
              'M<B',sum(cost(r,'M')<cost(r,'B') for r in subset), 'winners',dict(Counter(map(winners,subset))))
        print('medians: gates, reads1, reads256, bytes, attempts, setup/one/batch/total256 CPU us')
        for a in 'BHMC':
            plans = [r['results'][a] for r in subset]
            times = [round(median(median(sum(t[k] for k in keys) for t in p['times']) for p in plans)/1000,2)
                     for keys in ([0],[1],[2],[0,2])]
            print(a,median(p['gates'] for p in plans),median(cost(r,a,1) for r in subset),
                  median(cost(r,a) for r in subset),median(p['payload'] for p in plans),
                  median(p['attempts'] for p in plans),*times)
p,q = (rows[i:64:2] for i in (0,1))
print('max bytes',max(v['payload'] for r in rows for v in r['results'].values()))
print('P1-P6',sum(r['results']['M']['gates'] < r['results']['B']['gates'] for r in p),
      sum(cost(r,'M')<cost(r,'B') for r in p),sum(winners(r)=='M' for r in p),
      sum(cost(r,'M')<cost(r,'B') for r in q),sum(cost(r,'M',1)>=cost(r,'B',1) for r in rows),
      sum(r['results']['M']['gates']==r['results']['B']['gates'] for r in rows[80:]))
