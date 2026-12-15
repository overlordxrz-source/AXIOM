"""Set semantics correction; keep original occurrence-priced data for comparison."""
from experiments.f013 import group, fixed, cost, equivariant
from collections import Counter
from itertools import product
from functools import cache
from pathlib import Path
import json, hashlib


@cache
def exhaustive(masks):
    return min(m.bit_count()+2*sum(not (m & a) for a in masks) for m in range(128))


def verify(f, i, j):
    value = (1 if f[i] else 2) if i == j else cost(f[i], f[j])
    masks = tuple(sum(1 << (x-1) for x in f[k]) for k in sorted({i,j}))
    assert value == exhaustive(masks)
    return value


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    cols,p,d = zip(*group())
    maps = [equivariant(p,t) for t in (p,d)]
    assert maps == [1,0] and len(cols)==168
    assert exhaustive(()) == 0 and verify([set()],0,0)==2 and verify([set(),set()],0,1)==4
    fs = [list(map(fixed,t)) for t in (p,d)]
    raw, corrected, changed = Counter(), Counter(), []
    for i,j in product(range(len(cols)), repeat=2):
        old = tuple(cost(f[i],f[j]) for f in fs)
        new = tuple(verify(f,i,j) for f in fs)
        raw['%s,%s'%old] += 1
        corrected['%s,%s'%new] += 1
        if old != new:
            assert i==j and old==(4,4) and new==(2,2) and not any(f[i] for f in fs)
            changed.append(cols[i])
    assert raw == json.loads(Path('results/F013/run.json').read_text())['counts']
    assert len(changed)==48 and corrected['1,2']==corrected['2,1']==2184
    print(json.dumps(dict(counts=corrected, changed=changed, maps=maps,
          stamp=hashlib.sha256(Path('research/stamps/F013b/digicert.tsr').read_bytes()).hexdigest())))
