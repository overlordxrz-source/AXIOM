# own check: deterministic-query game on finite grids, straight from the loss definition
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr, combinations
from functools import lru_cache
import numpy as np, sys, time
from scipy.optimize import linprog
def cost(a,j,t):
    s=F(0)
    for i,x in enumerate(a,1):
        lam=F(1,2**(i+1))
        s+= lam*max(x-t,0) if i<=j else lam*max(t-x,0)
    return s
def solve(n,K,vals,ts,rand):
    L=list(cwr(vals,n)); C={}
    for a in L:
        for t in ts: C[a,t]=tuple(cost(a,j,t) for j in range(n+1))
    lp=[0]
    def leaf(S):
        best=F(0) if not rand else 0.0
        for t in ts:
            rows={C[a,t] for a in S}
            if not rand:
                v=min(max(r[j] for r in rows) for j in range(n+1))
            else:
                if any(all(r[j]==0 for r in rows) for j in range(n+1)): continue
                A=np.array([[float(x) for x in r]+[-1.0] for r in rows])
                res=linprog([0]*(n+1)+[1],A_ub=A,b_ub=np.zeros(len(A)),A_eq=[[1]*(n+1)+[0]],b_eq=[1],bounds=[(0,None)]*(n+2),method='highs')
                assert res.status==0; lp[0]+=1
                v=res.fun
            if v>best: best=v
        return best
    memo={}
    def val(S,q,k):
        key=(q,tuple((i,S[0][i]) for i in sorted(q)))
        if key in memo: return memo[key]
        if k==0: r=leaf(S)
        else:
            r=min(after(S,q,k,i) for i in range(n) if i not in q)
        memo[key]=r; return r
    def after(S,q,k,i):
        g={}
        for a in S: g.setdefault(a[i],[]).append(a)
        return max(val(T,q|{i},k-1) for T in g.values())
    first=[after(L,frozenset(),K,i) for i in range(n)]
    # fixed sets
    fixed={}
    for Q in combinations(range(n),K):
        g={}
        for a in L: g.setdefault(tuple(a[i] for i in Q),[]).append(a)
        fixed[tuple(i+1 for i in Q)]=max(val(T,frozenset(Q),0) for T in g.values())
    return first,fixed,len(L),lp[0]
if __name__=="__main__":
    for n,K,den,td,rand in [(3,2,10,20,0),(3,2,20,40,0),(3,2,10,20,1),(3,1,8,40,0),(4,3,11,22,0),(2,1,20,40,0),(2,1,20,40,1)]:
        t0=time.time()
        vals=[F(i,den) for i in range(den+1)]; ts=[F(i,td) for i in range(td+1)]
        f,fx,nl,lps=solve(n,K,vals,ts,rand)
        b=min(fx,key=fx.get)
        print(n,K,'grid',den,td,'rand' if rand else 'det','lists',nl,'LPs',lps,'first-query values',[str(x) if not rand else round(x,7) for x in f],'inverse of min',1/min(f),'best fixed',b,1/fx[b],'%.1fs'%(time.time()-t0),flush=True)
