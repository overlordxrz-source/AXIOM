# new statement of the first lemma: sup_t min_sigma max_x, both slot rules, n=4, several transcripts; wrong order as control
import numpy as np, itertools
from scipy.optimize import linprog
n=4; lam=[2.0**-(i+1) for i in range(1,n+1)]
U=lambda m:(1-2.0**-m)/(6-4*2.0**-m); Us=lambda m:(1-2.0**-m)/8
def c(a,j,t): return sum(lam[i]*max(a[i]-t,0) for i in range(j))+sum(lam[i]*max(t-a[i],0) for i in range(j,n))
def completions(obs):
    pts=sorted(set([0,1]+list(obs.values())+list(np.linspace(0,1,6))))
    return [x for x in itertools.product(pts,repeat=n) if all(x[i]<=x[i+1] for i in range(n-1)) and all(x[i-1]==v for i,v in obs.items())]
for obs in ({},{2:.3},{1:.2,3:.7},{2:.1,4:.9},{1:0.,2:.5},{3:.4},{2:.5,3:.5}):
    C=completions(obs); k=[0]+sorted(obs)+[n+1]; val={0:0.,n+1:1.,**obs}
    runs=[(k[i],k[i+1]-k[i]-1,val[k[i+1]]-val[k[i]]) for i in range(len(k)-1) if k[i+1]-k[i]>1]
    f=[max([2.0**-i*w*V(m) for i,m,w in runs],default=0) for V in (U,Us)]
    d=r=0; wrong=0
    for t in np.linspace(0,1,601):
        M=np.array([[c(x,j,t) for j in range(n+1)] for x in C])
        d=max(d,M.max(0).min()); wrong=max(wrong,M.min(1).max())
        if int(round(t*600))%4==0:
            s=linprog([0]*(n+1)+[1],A_ub=np.c_[M,-np.ones(len(M))],b_ub=np.zeros(len(M)),A_eq=[[1]*(n+1)+[0]],b_eq=[1],bounds=[(0,None)]*(n+1)+[(None,None)],method='highs'); r=max(r,s.fun)
    print(obs,'det %.6f formula %.6f | rand %.6f formula %.6f | order max_x min_slot: %.1e'%(d,f[0],r,f[1],wrong))
