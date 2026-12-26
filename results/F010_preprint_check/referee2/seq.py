# n=3 randomized queries, sequence-form LP on a grid (restricted adversary => lower bound on true value)
import numpy as np, time
from itertools import combinations_with_replacement as cwr
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def run(n,K,vals,ts):
    id={}
    def var(k): return id.setdefault(k,len(id))
    L=list(cwr(range(len(vals)),n)); er=[];ec=[];ev=[];e=0
    A=[];b=[]
    z=var('z'); rows=[];cols=[];vs=[];r=0
    eqs=set(); 
    def hists(a):
        # all histories (tuple of (index,value)) of length K consistent with a
        H=[()]
        for k in range(K):
            H=[h+((i,a[i]),) for h in H for i in range(n) if i not in [x[0] for x in h]]
        return H
    def addflow(h):
        # w(h,i) sum over i = w(parent query)
        if ('f',h) in eqs: return
        eqs.add(('f',h))
        nonlocal e
        if len(h)<K:
            for i in range(n):
                if i not in [x[0] for x in h]: er.append(e);ec.append(var(('w',h,i)));ev.append(1.)
            if h: er.append(e);ec.append(var(('w',h[:-1],h[-1][0])));ev.append(-1.);b.append(0.)
            else: b.append(1.)
            e+=1
        else:
            for t in range(len(ts)):
                for j in range(n+1): er.append(e);ec.append(var(('y',h,t,j)));ev.append(1.)
                er.append(e);ec.append(var(('w',h[:-1],h[-1][0])));ev.append(-1.);b.append(0.);e+=1
    lam=[2.**-(i+2) for i in range(n)]
    for a in L:
        H=hists(a)
        for h in H:
            for k in range(K+1): addflow(h[:k])
        for t in range(len(ts)):
            c=[sum(lam[k]*(max(vals[a[k]]-ts[t],0) if k<j else max(ts[t]-vals[a[k]],0)) for k in range(n)) for j in range(n+1)]
            for h in H:
                for j in range(n+1):
                    if c[j]: rows.append(r);cols.append(var(('y',h,t,j)));vs.append(c[j])
            rows.append(r);cols.append(z);vs.append(-1.);r+=1
    N=len(id);c=np.zeros(N);c[z]=1
    res=linprog(c,A_ub=coo_matrix((vs,(rows,cols)),(r,N)).tocsr(),b_ub=np.zeros(r),A_eq=coo_matrix((ev,(er,ec)),(e,N)).tocsr(),b_eq=b,bounds=(0,None),method='highs')
    return res.status,res.fun,1/res.fun,N,r
for n,K,g,tg in [(2,1,4,40),(3,2,5,10),(3,1,4,10)]:
    t0=time.time();print(n,K,run(n,K,[i/g for i in range(g+1)],[i/tg for i in range(tg+1)]),'%.1fs'%(time.time()-t0),flush=True)
