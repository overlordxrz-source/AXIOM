"""Independent search. Each subtree gives two worst answer times, with no deadline imposed."""
from itertools import product
from functools import lru_cache

def possibilities(rows):
    @lru_cache(None)
    def visit(items):
        vary = [len(set(r[i] for r in items)) == 2 for i in (-2,-1)]
        if not any(vary):
            return ((0,0),)
        timings = set()
        for j in range(len(items[0])-2):
            left = tuple(r for r in items if not r[j])
            right = tuple(r for r in items if r[j])
            if not left or not right:
                continue
            for L,R in product(visit(left),visit(right)):
                timings.add(tuple(1+max(a,b) if v else 0 for a,b,v in zip(L,R,vary)))
        return tuple(t for t in timings if not any(x<=t[0] and y<=t[1] and (x,y)!=t for x,y in timings))
    res = visit(tuple(rows))
    a = min(x for x,y in res)
    b = min(y for x,y in res)
    c = min(max(t) for t in res)
    e = min(max(x,y) for x,y in res if x==a)
    return (a,b,c,e,min(max(x,y) for x,y in res if y==b)), sorted(res)

def generate(a,b,shared,blocked,mode='unique'):
    # Independently arrange F-only, shared, G-only inputs, then auxiliary bits.
    for q in product([0,1],repeat=a+b-shared):
        aux = tuple(min(q[-1],q[j]) for j in range(a-blocked,a))
        values = q[:a-blocked]+aux
        yes = sum(values)==1 if mode=='unique' else max(values)==1
        yield q+aux+(yes,max(q[-b:]))

def generate2(k,h,l,p,q):
    if l==0:
        yield from (r[:-2]+(r[-1],r[-2]) for r in generate(k,k+h,k,q))
        return
    if h==0:
        yield from generate(k,k+l,k,p)
        return
    for v in product((False,True),repeat=h+k+l):
        u,x,w = v[:h],v[h:h+k],v[h+k:]
        # Reverse ordering within the X group and gate by the last bit of U and V.
        d=tuple(w[-1] and t for t in x[k-p:])
        r=tuple(u[-1] and t for t in x[k-q:])
        f=(u.count(True)==1)^((x[:k-p]+d).count(True)==1)
        g=(w.count(True)==1)^((x[:k-q]+r).count(True)==1)
        yield v+r+d+(f,g)

def trial(k,h,l,p,q):
    t,front = possibilities(generate2(k,h,l,p,q))
    c=h+k+l
    print((k,h,l,p,q),t,front)
    assert t==(h+k,l+k,c,c+p,c+q)
    return t
expected={(a,b,c,e,f) for a,b in product([1,2,3],repeat=2) for c,e,f in product(range(1,7),repeat=3) if max(a,b)<=c<=min(e,f)<=max(e,f)<=a+b and (c!=a or e==a) and (c!=b or f==b)}
observed=set()
for k,h,l in product(range(4),repeat=3):
    if 1<=h+k<=3 and 1<=l+k<=3:
        for p,q in product(range(k+1 if l else 1),range(k+1 if h else 1)):
            observed.add(trial(k,h,l,p,q))
assert expected==observed
print('distinct tuples',len(observed))
for t in [(2,1,2,2,1),(3,1,1,2,3),(3,1,1,3,3),(3,1,1,0,3)]:
    trial(*t)
