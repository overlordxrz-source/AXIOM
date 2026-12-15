"""Freeze row-indexed probabilities before evaluating the new runs."""
import json
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
from itertools import permutations
from axiom.universe import ops as u


def bits(x):
    return [int(t) for b in bytes.fromhex(x) for t in f'{b:08b}']


def cells():
    edges = u.PAIRS
    perms = list(permutations(range(5)))
    transforms = {p:[edges.index(tuple(sorted((p[a],p[b])))) for a,b in edges] for p in perms}
    centers = {op:[p for p in perms if tuple(g[x] for x in p)==tuple(p[x] for x in g)]
               for op,g in u.OPS.items()}
    for x in u.all_states('graph'):
        if len(x) in (4,6):
            continue
        ids = [i for i,e in enumerate(edges) if e in x]
        images = {p:sum(1<<mapping[i] for i in ids) for p,mapping in transforms.items()}
        aut = sum(v==images[tuple(range(5))] for v in images.values())
        for op in u.OPS:
            idx = (len(x),op)
            orbit = [images[p] for p in centers[op]]
            if len(x)==5:
                orbit += [1023 ^ k for k in orbit]
            yield (idx,(idx,aut),(idx,min(images.values())),(idx,min(orbit)))


def fit(keys, masks):
    hist = defaultdict(lambda:[1,2])
    for y in masks:
        for k,v in zip(keys,y,strict=True):
            hist[k][0]+=v
            hist[k][1]+=1
    return [hist[k][0]/hist[k][1] for k in keys]


def brier(pred,y):
    return sum((a-b)**2 for a,b in zip(pred,y,strict=True))/len(y)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('requires assertions')
    data=json.loads(Path('results/AX13_dose/run.json').read_text())['seeds']
    masks=[bits(data[k]['fresh']['items']) for k in ('221','222')]
    assert [sum(y) for y in masks]==[797,583]
    for y in masks:
        assert len(y)==2416 and brier(y,y)==0 and brier(y,[1-i for i in y])==1
    out={'stamp':sha256(Path('research/stamps/AX18/digicert.tsr').read_bytes()).hexdigest()}
    for name,keys,n in zip(('base','aut','shape','joint'),zip(*cells()),(36,76,88,348),strict=True):
        assert len(set(keys))==n
        out[name]=dict(p=fit(keys,masks),cells=n,covered=len(keys),
                       cross=[brier(fit(keys,[masks[1-i]]),masks[i]) for i in (0,1)])
    print(json.dumps(out))
