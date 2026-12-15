"""AX17 descriptive reconstruction, no model training."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
from hashlib import sha256
from math import sqrt
import json
from axiom.universe import ops as u
from experiments.f013 import group, fixed


def summary(keys, a, b):
    cells = defaultdict(list)
    for i,k in enumerate(keys):
        cells[k].append(i)
    mu = var = Q(0)
    for ids in cells.values():
        n = len(ids)
        x,y = [sum(m[i] for i in ids) for m in (a,b)]
        mu += Q(x*y,n)
        if n>1:
            var += Q(x*y*(n-x)*(n-y),n*n*(n-1))
    actual = sum(x*y for x,y in zip(a,b))
    return dict(cells=len(cells), singletons=sum(len(v)==1 for v in cells.values()),
                actual=actual, mean=str(mu), sd=sqrt(var), variance=str(var),
                residual=float(actual-mu),z=float(actual-mu)/sqrt(var) if var else None)


def action(x,p):
    return frozenset(tuple(sorted((p[a],p[b]))) for a,b in x)


def graph():
    inp = json.loads(Path('results/AX13_dose/run.json').read_text())['seeds']
    masks = []
    for seed in ('221','222'):
        t = inp[seed]['fresh']
        m = [int(bit) for v in bytes.fromhex(t['items']) for bit in f'{v:08b}']
        assert len(m)==2416 and sum(m)==t['correct']
        masks.append(m)
    E = frozenset(u.PAIRS)
    rows = [(x,g) for x in u.all_states('graph') if len(x) not in (4,6) for g in u.OPS]
    pos = {r:i for i,r in enumerate(rows)}
    assert len(rows)==len(pos)==2416
    perms = list(permutations(range(5)))
    central = {g:[p for p in perms if all(p[t[i]]==t[p[i]] for i in range(5))]
               for g,t in u.OPS.items()}
    keys = defaultdict(list)
    pairs = []
    for i,(x,g) in enumerate(rows):
        flip = E-x
        assert E-flip==x and action(flip,u.OPS[g])==E-u.apply_op('graph',x,g)
        j = pos[flip,g]
        if i<j:
            pairs.append((i,j))
        orbit = {p:action(x,p) for p in perms}
        stabilizer = {p for p,y in orbit.items() if y==x}
        assert stabilizer=={p for p in perms if action(flip,p)==flip}
        assert len(stabilizer)*len(set(orbit.values()))==120
        k = (len(x),g)
        keys['base'].append(k)
        keys['aut'].append((k,len(stabilizer)))
        keys['shape'].append((k,min(tuple(sorted(y)) for y in orbit.values())))
        xs = [orbit[p] for p in central[g]]
        if len(x)==5:
            xs += [E-y for y in xs]
        keys['joint'].append((k,min(tuple(sorted(y)) for y in xs)))
    assert len(pairs)==1208
    def discord(m):
        return sum(m[i]!=m[j] for i,j in pairs)
    perfect = [1]*len(rows)
    assert discord(perfect)==0 and discord([int(i<pos[E-x,g]) for i,(x,g) in enumerate(rows)])==1208
    perfect[0]=0
    assert discord(perfect)==1
    out = {k:summary(v,*masks) for k,v in keys.items()}
    assert out['base']['actual']==331 and Q(out['base']['mean'])==Q(19337,84)
    out['discord'] = list(map(discord,masks))
    out['absorption'] = 1-out['joint']['residual']/out['base']['residual']
    return out


def shift(x,k=1):
    return {(i-1+k)%7+1 for i in x}


def fano():
    dual = [(fixed(p),fixed(d)) for _,p,d in group()]
    counts = Counter()
    for a,b in product(dual,repeat=2):
        truths = [bool(x&y) for x,y in zip(a,b)]
        if truths[0]==truths[1]:
            continue
        assert len(a[0])==len(a[1]) and len(b[0])==len(b[1])
        for i,(x,y) in enumerate(zip(a,b)):
            correct = truths[i]
            counts['n']+=1
            counts['coherent']+=bool(shift(x)&shift(y))==correct
            counts['scramble_errors']+=bool(x&shift(y))!=correct
            counts['repair']+=bool(x&shift(shift(y),-1))==correct
            counts['swap_flips']+=bool(a[1-i]&b[1-i])!=correct
            counts['dummy_correct']+=(False==correct)
    assert counts['n']==2*(2184+2184)
    return counts


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    print(json.dumps(dict(graph=graph(),fano=fano(),stamp=sha256(
        Path('research/stamps/AX17/digicert.tsr').read_bytes()).hexdigest()),indent=2))
