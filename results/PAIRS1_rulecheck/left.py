"""left(sol,kind,n): whatever n pairs (or n companions) are kept, at least how many loops have no valid pair among them?  Returns (number left by the best set found, certified lower bound)."""
import numpy as np
from collections import Counter
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import csr_matrix
def left(sol,kind,n=19,limit=60):
    w=Counter(frozenset(tuple(sorted(p)) for p in s) for s in sol); S=list(w); K=sum(w.values()); ps=sorted({p for s in S for p in s}); el=sorted({a for p in ps for a in p}); pi={p:i for i,p in enumerate(ps)}; ei={a:i for i,a in enumerate(el)}; nx=len(el) if kind=='parts' else 0; N=nx+len(ps)+len(S); r,c,v,hi=[],[],[],[]; m=0
    def row(d,h):
        nonlocal m
        for j,x in d.items(): r.append(m);c.append(j);v.append(x)
        hi.append(h);m+=1
    for t,s in enumerate(S): d={nx+pi[p]:-1 for p in s}; d[nx+len(ps)+t]=1; row(d,0)
    if kind=='parts':
        for p in ps:
            for a in set(p): row({nx+pi[p]:1,ei[a]:-1},0)
        row({j:1 for j in range(nx)},n)
    else: row({nx+j:1 for j in range(len(ps))},n)
    cost=np.zeros(N); cost[nx+len(ps):]=[-w[s] for s in S]; integ=np.zeros(N); integ[:nx if kind=='parts' else len(ps)]=1
    z=milp(cost,constraints=LinearConstraint(csr_matrix((v,(r,c)),shape=(m,N)),-np.inf,hi),integrality=integ,bounds=Bounds(0,1),options=dict(time_limit=limit))
    return (K+round(z.fun) if z.x is not None else None),max(0,K+int(np.ceil(z.mip_dual_bound-1e-6)))
