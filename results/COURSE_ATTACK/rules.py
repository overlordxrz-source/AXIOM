# worst-case regret of simple reading rules in the F010 game, by letting an adversary choose each answer on a grid
import sys
from functools import lru_cache
from fractions import Fraction as Fr
def U(m):
    if m==0: return 0.0
    x=2.0**-m; return (1-x)/(6-4*x)
def A(n,K):
    s=2**K/U(n-K); k=K-1
    while k>=1: s+=2**(k-1)/U(1); k-=2
    return 1/s
def runs(st,n):
    # st: tuple of (pos,val) sorted
    pts=((0,0.0),)+st+((n+1,1.0),)
    for (p,a),(q,b) in zip(pts,pts[1:]):
        if q-p>1: yield p,q,a,b,2.0**-p*(b-a)*U(q-p-1)
def cost(st,n): return max([r[4] for r in runs(st,n)] or [0.0])
def add(st,p,v): return tuple(sorted(st+((p,v),)))
def solve(n,K,G,rule=None):
    vals=[i/G for i in range(G+1)]
    @lru_cache(None)
    def V(st,k):
        if k==0: return cost(st,n)
        have=dict(st); free=[p for p in range(1,n+1) if p not in have]
        def after(p):
            lo=max([v for q,v in st if q<p] or [0.0]); hi=min([v for q,v in st if q>p] or [1.0])
            return max(V(add(st,p,v),k-1) for v in vals if lo-1e-12<=v<=hi+1e-12)
        if rule is None: return min(after(p) for p in free)
        return after(rule(st,k,n,K,free,vals))
    first=None
    if rule is None:
        r={p:max(V(((p,v),),K-1) for v in vals) for p in range(1,n+1)}
        m=min(r.values()); first=[p for p in r if r[p]<m*(1+1e-9)]
        return m,first,{p:round(r[p]/m,3) for p in r}
    return V((),K),None,None
def fixed(st,k,n,K,free,vals): return free[0]
def mid_pos(st,k,n,K,free,vals):   # bisect the longest unread block
    p,q,*_=max(runs(st,n),key=lambda r:(r[1]-r[0],-r[0])); return (p+q)//2
def mid_worst(st,k,n,K,free,vals): # go to the block that costs most now, read its middle
    p,q,*_=max(runs(st,n),key=lambda r:(r[4],-r[0])); return (p+q)//2
def first_worst(st,k,n,K,free,vals): # go to the block that costs most now, read its heaviest value
    p,q,*_=max(runs(st,n),key=lambda r:(r[4],-r[0])); return p+1
def second_worst(st,k,n,K,free,vals): # same, but its second value if there is one
    p,q,*_=max(runs(st,n),key=lambda r:(r[4],-r[0])); return min(p+2,q-1)
def greedy(st,k,n,K,free,vals): # one step ahead: smallest worst cost after this read
    def w(p):
        lo=max([v for q,v in st if q<p] or [0.0]); hi=min([v for q,v in st if q>p] or [1.0])
        return max(cost(add(st,p,v),n) for v in vals if lo-1e-12<=v<=hi+1e-12)
    return min(free,key=lambda p:(round(w(p),12),p))
def alt(par):
    def r(st,k,n,K,free,vals):
        have=dict(st)
        for p in range(par,K+1,2):
            if p not in have: return p
        # then go where it costs most
        p,q,*_=max(runs(st,n),key=lambda x:(x[4],-x[0])); return p+1
    return r
R=[('first K, fixed',fixed),('middle of longest',mid_pos),('middle of costliest',mid_worst),('heaviest of costliest',first_worst),('second of costliest',second_worst),('greedy 1 step',greedy),('odd ones, then costliest',alt(1)),('even ones, then costliest',alt(2))]
if __name__=='__main__':
    print('n K G | best(grid) formula | best openings | '+' | '.join(a for a,_ in R))
    for n,K,G in [(4,2,104),(5,2,104),(6,2,104),(7,2,104),(8,2,104),(4,3,40),(5,3,40),(6,3,40),(7,3,40),(8,3,40),(6,4,16),(7,4,16),(8,4,16)]:
        b,f,o=solve(n,K,G)
        print(n,K,G,'| %.5f %.5f'%(b,A(n,K)),f,'mid',(n+1)/2,'|',' | '.join('%.2f'%(solve(n,K,G,r)[0]/b) for _,r in R),flush=True)
