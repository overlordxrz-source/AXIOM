import sys; sys.path.insert(0,sys.argv[1]); from rv import *
r=np.random.default_rng(12)
# (D) A = the note's 2delta after the best nondecreasing relabelling of source weights
def invb(a,b):
    a=np.r_[a,0];b=np.r_[b,0];return max(0,max(b[i]-b[j] for i in range(len(a)) for j in range(len(a)) if a[i]<=a[j]+1e-12))
w=0
for _ in range(400):
    k=r.integers(2,14);a=r.integers(0,6,k)/5.;b=r.random(k)*(r.random(k)<.8);A=np.r_[a,0];B=np.r_[b,0]
    phi=lambda x:.5*(B[A<=x+1e-12].max()+B[A>=x-1e-12].min()); p=np.array([phi(x) for x in A]);o=np.argsort(A);assert (np.diff(p[o])>=-1e-12).all();w=max(w,abs(2*abs(p-B).max()-invb(a,b)))
print('(D) |2delta after best monotone relabelling - largest inversion| over 400 random tables: %.1e'%w)
# ties
print('(D2) source tie broken by target: inversion',invb(np.array([1.,1.]),np.array([1.,.5])),'; source order, target tie:',invb(np.array([1.,.5]),np.array([1.,1.])))
# (E) randomised questions with a FIXED slot per transcript
def val(W,lam,ts,prob,qs):
    best=0;m=len(W)
    for t in ts:
        C=costs(W,lam,t);opts=[np.zeros(m)]
        for q,pr in zip(qs,prob):
            for v in np.unique(W[:,q]):
                gp=np.flatnonzero(W[:,q]==v);new=[]
                for o in opts:
                    for s in range(C.shape[1]): x=o.copy();x[gp]+=pr*C[gp,s];new.append(x)
                new=np.unique(np.round(new,12),axis=0)
                # keep nondominated
                keep=[i for i in range(len(new)) if not ((new<=new[i]).all(1)&(new<new[i]).any(1)).any()];opts=[new[i] for i in keep]
        best=max(best,min(o.max() for o in opts))
    return best
ts=np.linspace(0,1,25);found=None;best=(0,)
import time;t0=time.time();tried=0
while time.time()-t0<45:
    n=3;m=3;W=np.sort(r.integers(0,5,(m,n)),1)/4.;lam=r.choice([1,2,3,4,6],n).astype(float);qs=(0,1,2) if r.random()<.5 else tuple(r.choice(3,2,False));pr=np.ones(len(qs))/len(qs);tried+=1
    j=val(W,lam,ts,pr,qs)
    if j<1e-9: continue
    p=max(val(W[[a,b]],lam,ts,pr,qs) for a,b in ((0,1),(0,2),(1,2)))
    if j-p>best[0]+1e-9: best=(j-p,j,p,W.tolist(),lam.tolist(),qs)
print('(E) fixed slot, random question, tried',tried,'largest gap',best)
if len(best)>1:
    W=np.array(best[3]);lam=np.array(best[4]);qs=best[5];pr=np.ones(len(qs))/len(qs);tt=np.linspace(0,1,481);print('    fine t:',val(W,lam,tt,pr,qs),max(val(W[[a,b]],lam,tt,pr,qs) for a,b in ((0,1),(0,2),(1,2))))
# (F) the toy: 97 answers, 3 sources, 6 steps, operation 0 wrong everywhere
S,Q,L,m=97,12,6,3;cb=np.array(list(itertools.product(range(m),repeat=L)));hit=[];Dn=[];D2=[]
for seed in range(12):
    r=np.random.default_rng(9000+seed);op=np.stack([r.permutation(S) for _ in range(Q)]);ok=np.zeros((m,Q),bool)
    while not (ok[:,1:].any(0).all() and (ok.sum(1)>=4).all()): ok=r.random((m,Q))<.5;ok[:,0]=False
    f=np.stack([[op[q] if ok[s,q] else r.permutation(S) for q in range(Q)] for s in range(m)])
    for _ in range(300):
        x=r.integers(S);c=r.integers(Q,size=L);c[r.integers(L)]=0;y=x;v=np.full(len(cb),x)
        for k,q in enumerate(c): y=op[q][y];v=f[cb[:,k],q,v]
        hit.append((v==y).any());E=len(np.unique(v));Dn.append(E);D2.append(len(np.unique(cb[:, [i for i in range(L)]],axis=0)))
Dn=np.array(Dn);print(f'(F) toy, own seeds: some wrong combination gives the right answer in {np.mean(hit):.1%}; mean number of different final answers {Dn.mean():.1f} of 97; mean E/S {np.mean(Dn/S):.1%}; mean 1-(1-1/S)^E {np.mean(1-(1-1/S)**Dn):.1%}; largest value that formula can take with E<=97: {1-(1-1/97)**97:.1%}')
