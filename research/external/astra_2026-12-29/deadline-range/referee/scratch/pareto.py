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
    return (a,b,c,e),sorted(res)

def generate(a,b,shared,blocked,mode='unique'):
    # Independently arrange F-only, shared, G-only inputs, then auxiliary bits.
    for q in product([0,1],repeat=a+b-shared):
        aux = tuple(min(q[-1],q[j]) for j in range(a-blocked,a))
        values = q[:a-blocked]+aux
        yes = sum(values)==1 if mode=='unique' else max(values)==1
        yield q+aux+(yes,max(q[-b:]))

observed=set()
expected={(a,b,c,e) for a,b in product([1,2,3],repeat=2) for c,e in product(range(1,7),repeat=2) if max(a,b)<=c<=e<=a+b and (c!=a or e==a)}
for a,b in product([1,2,3],repeat=2):
    for shared in range(min(a,b)+1):
        for blocked in range(1 if shared==b else shared+1):
            t,front=possibilities(generate(a,b,shared,blocked))
            print((a,b,shared,blocked),t,front)
            assert t==(a,b,a+b-shared,a+b-shared+blocked)
            observed.add(t)
assert observed==expected
print('distinct tuples',len(observed))
for mode,cost in [('unique',5),('OR',4)]:
    sample=possibilities(generate(2,3,2,2,mode))
    print(mode,sample)
    assert sample[0]==(2,3,3,cost)
