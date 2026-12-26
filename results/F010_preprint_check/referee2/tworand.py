# own check: n=2,K=1 randomized query, full LP (slot law may depend on query, observed value and t)
import numpy as np, sys
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def run(vals,ts):
    idx={};N=[2]  # var0=p1, var1=p2
    def y(i,v,t,j):
        k=(i,v,t,j)
        if k not in idx: idx[k]=N[0];N[0]+=1
        return idx[k]
    z=None;R=[];Cc=[];V=[];r=0
    er=[];ec=[];ev=[];e=0
    for i in (0,1):
        for v in range(len(vals)):
            for t in range(len(ts)):
                for j in range(3): er.append(e);ec.append(y(i,v,t,j));ev.append(1.)
                er.append(e);ec.append(i);ev.append(-1.);e+=1
    lam=[.25,.125]
    zi=N[0]
    for u in range(len(vals)):
        for w in range(u,len(vals)):
            a=(vals[u],vals[w])
            for t in range(len(ts)):
                for i,v in ((0,u),(1,w)):
                    for j in range(3):
                        c=sum(lam[k]*(max(a[k]-ts[t],0) if k<j else max(ts[t]-a[k],0)) for k in (0,1))
                        if c: R.append(r);Cc.append(y(i,v,t,j));V.append(c)
                R.append(r);Cc.append(zi);V.append(-1.);r+=1
    n=zi+1
    er+= [e,e];ec+=[0,1];ev+=[1.,1.]
    beq=np.zeros(e+1);beq[e]=1
    c=np.zeros(n);c[zi]=1
    res=linprog(c,A_ub=coo_matrix((V,(R,Cc)),(r,n)).tocsr(),b_ub=np.zeros(r),A_eq=coo_matrix((ev,(er,ec)),(e+1,n)).tocsr(),b_eq=beq,bounds=(0,None),method='highs')
    return res.status,res.fun,res.x[0],n,r
g=lambda k:[i/k for i in range(k+1)]
print('vals 0,.5,1; t grid 1/2 ',run(g(2),g(2)))
print('vals 0,.5,1; t grid 1/200',run(g(2),g(200)))
print('vals 1/8; t grid 1/100',run(g(8),g(100)))
print('vals {0,1}; t fine .3-.6 + .5',run([0,1],[.3+.0001*i for i in range(3001)]))
