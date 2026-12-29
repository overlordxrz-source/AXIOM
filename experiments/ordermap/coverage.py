"""Reconstruct inclusion from the catalogue draw, not from any output ranking."""
from pathlib import Path
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'bridge29'))
from transfer import read,stems
from collections import Counter
laws=read('INNER4/merged.json')['laws']
items=[(g['id'],x) for g in laws for x in g['situations']]
low=np.load('results/FARORDER/scores.npz')['low']
counts=Counter()
for seed in range(129,149):
    rng=np.random.default_rng(seed)
    for group in laws:
        cand=[i for i,(g,x) in enumerate(items) if low[i] and g==group['id']]
        if not cand:
            continue
        a=items[rng.choice(cand)][1]
        b=rng.choice([x for g,x in items if g==group['id'] and x['field']!=a['field']
                      and set(stems(x['name'])).isdisjoint(stems(a['name']))])
        if group['id']=='R24':
            counts[a['id'],b['id']]+=1
print(sorted(counts.items()))
print('R24',sum(counts.values()),'plank',sum(v for k,v in counts.items() if 'R24.2' in k))
