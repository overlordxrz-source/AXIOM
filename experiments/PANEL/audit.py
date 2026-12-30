"""Single policy replay. Values are obtained only from a charged read."""
from collections import Counter
import itertools,random

def cycle(out):
    unseen=(1<<len(out))-1
    while unseen:
        mask=unseen
        sources=unseen
        while mask and sources:
            bit=mask & -mask
            sources &= ~out[bit.bit_length()-1]
            mask ^= bit
        if not sources:
            return True
        unseen ^= sources
    return False

def schedule(m,n,side,method,seed,support):
    # Relabel randomly so raw chronological and source order provide no information.
    rows=list(range(m))
    cols=list(range(n))
    rng=random.Random(seed)
    rng.shuffle(rows)
    rng.shuffle(cols)
    if method=='rows':
        yield from itertools.product(rows,cols)
    elif method=='columns':
        for j in cols:
            for i in rows:
                yield i,j
    elif method=='scatter':
        for z in rng.sample(range(m*n),side*side):
            yield rows[z//n],cols[z%n]
    elif method=='strip':
        for k in range(0,m,2):
            for j in cols:
                for i in rows[k:k+2]:
                    yield i,j
    elif method=='square':
        yield from itertools.product(rows[:side],cols[:side])
    else:
        assert method in ('target','random_probe')
        pool=cols[:side]
        yield from itertools.product(rows[:2],pool)
        remaining={i:list(pool) for i in rows[2:]}
        while remaining:
            for i in list(remaining):
                options=remaining[i]
                if len(options)==1:
                    yield i,options[0]
                    del remaining[i]
                    continue
                choices=list(itertools.combinations(options,2))
                if method=='target':
                    pair=min(choices,key=lambda p:support.get(frozenset(p),m+1))
                else:
                    pair=rng.choice(choices)
                for j in pair:
                    yield i,j
                    options.remove(j)
                if not options:
                    del remaining[i]

def replay(m,n,read,gt,side,method,seed):
    budget=side**2
    seen={}
    out=[0]*n
    support=Counter()
    for step,(i,j) in enumerate(schedule(m,n,side,method,seed,support),1):
        earlier=seen.setdefault(i,{})
        assert j not in earlier and 0<=i<m and 0<=j<n
        x=read(i,j)
        changed=False
        for k,y in earlier.items():
            if gt(y,x):
                a,b=k,j
            elif gt(x,y):
                a,b=j,k
            else:
                continue
            if method=='target':
                support[frozenset((a,b))]+=1
            if not out[a] & (1<<b):
                changed=True
                out[a]|=1<<b
        earlier[j]=x
        if changed and cycle(out):
            return step
        if step==budget:
            return None
    raise AssertionError('short schedule')
