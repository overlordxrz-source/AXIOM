"""A better DISCOVERER that the flat world cannot see. Same chains world as wipe_device.py (8 parts, chains of 6, shares 2^-j).
After the wipe: a life of 40 problems in ONE new world whose part names are new. Both arms learn from each solved chain.
fresh   : part frequencies with one extra count each (the 'names' rule of the device)
carried : keeps only one fact from earlier worlds, 'shares fall like 2^-j, I do not know for which part' (exact Bayes over the 40,320 assignments); no name, no chain.
mixture : fresh learner given that fact as one of three equally likely hints (2^-j, 1.3^-j, equal shares) : the cheap rival
Cost: expected rank with ties shared, one possibility per step. Worlds: shaped / flat."""
import numpy as np, itertools, sys
m,L=8,6; M=m**L; W=np.stack(np.unravel_index(np.arange(M),(m,)*L),1); CNT=np.stack([(W==j).sum(1) for j in range(m)],1).astype(float)
KU,inv,mult=np.unique(CNT,axis=0,return_inverse=True,return_counts=True); inv=inv.ravel()      # 1716 count types
PER=np.array(list(itertools.permutations(range(m)))); lf=lambda b:np.log(np.array([b**-j for j in range(m)])/sum(b**-j for j in range(m)))
def pred(ls,n):                       # log predictive of each type given counts n, averaging over assignments
    LP=ls[PER]; a=LP@n; ev=np.logaddexp.reduce(a); a=np.exp(a-a.max()); 
    return np.log(np.exp(KU@LP[a>1e-9].T)@a[a>1e-9]/a.sum()), ev-np.log(len(PER))
def step(score,k):
    s=score[k]; hi=mult[score>s+1e-12].sum(); eq=mult[abs(score-s)<=1e-12].sum(); return hi+(eq+1)/2
def life(r,flat):
    p=2.**-r.permutation(m); p/=p.sum(); n=np.zeros(m); C=[]
    for i in range(40):
        t=r.integers(0,M) if flat else r.choice(m,L,p=p)@(m**np.arange(L-1,-1,-1)); k=inv[t]
        a=KU@np.log((n+1)/(n.sum()+m)); b,e1=pred(lf(2.),n); c,e2=pred(lf(1.3),n); e3=-n.sum()*np.log(m); e=np.array([e1,e2,e3]); e=np.exp(e-e.max()); e/=e.sum()
        d=np.log(e[0]*np.exp(b)+e[1]*np.exp(c)+e[2]*m**-6.)
        C.append([step(np.round(x,9),k) for x in (a,b,d)]); n+=KU[k]
    return np.array(C)/((M+1)/2)
for flat in (0,1):
    A=np.array([life(np.random.default_rng([3,flat,l]),flat) for l in range(int(sys.argv[1]))])    # lives x problems x arms
    g=np.random.default_rng(9); T=A.mean(1); bs=[T[g.integers(0,len(T),len(T))].mean(0) for _ in range(4000)]
    for i,nm in ((1,'carried'),(2,'mixture')):
        q=np.quantile([x[i]/x[0] for x in bs],[.025,.975]); print('flat  ' if flat else 'shaped',nm,'/ fresh, whole life of 40: %.3f [%.3f, %.3f]'%(T[:,i].mean()/T[:,0].mean(),*q))
    for a,b in ((0,1),(1,2),(2,4),(4,10),(10,40)): print('   problems %d to %d, cost against chance: fresh %.4f carried %.4f mixture %.4f'%(a+1,b,*A[:,a:b].mean((0,1))))
