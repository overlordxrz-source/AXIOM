"""Reviewer's own code for SHELF4 (A) and HOLE1's finder (C). Reads states and jsons only; writes nothing."""
import json, sys, itertools as I, random, numpy as np
D="/private/tmp/claude-501/s/723110316957/scratchpad/"; R=D+"review_shelf4/repo/"; sys.path.insert(0,R+"experiments/hole")
from facts import F; K=list(F); N=json.load(open(R+"results/HOLE1/far.json")); nk=np.array([K.index(x["kind"]) for x in N]); n,P=12,len(N)
rng=np.random.default_rng(5)
S=np.load(D+"shelf3/long_states.npy",mmap_mode="r"); print("states",S.shape)
unit=lambda z: z/np.linalg.norm(z,axis=1,keepdims=True)
def places(qc,Sh,sd,mu):            # qc: centred stories; returns place of 38 notes + 8 passages among the 4000
    q=unit(qc/sd); s=unit((Sh-mu)/sd); M=q@s.T; lot=M[:,P+8:]; return 1+np.stack([(lot>M[:,[j]]).sum(1) for j in range(P+8)],1)
def T(d): m=d.mean(); h=2.201*d.std(ddof=1)/len(d)**.5; return "%.3f [%.3f, %.3f]"%tuple(10**x for x in (m,m-h,m+h))
own=np.arange(n)[:,None]==nk[None]
def con(L,kind=None):
    o=own if kind is None else (kind[:,None]==nk[None]); return np.array([L[i][o[i]].mean()-L[i][~o[i]].mean() for i in range(n)])
def tell(name,pl):
    p=pl[:,:P]; L=np.log10(p); d=con(L); a=[L[i][own[i]].mean() for i in range(n)]; print(f"{name:58s} own mid {np.median(p[own]):6.0f} other mid {np.median(p[~own]):6.0f} kind-mid {10**np.median(a):6.0f} factor {T(d)}  own in first 20 {np.mean(p[own]<=20):.2f}, first 100 {np.mean(p[own]<=100):.2f}; known {pl[[K.index(k) for k in ('order',)*3+('land',)+('fund',)*4],np.arange(P,P+8)].tolist()}"); return d
X=S[:,3].astype(float); Q,Sh=X[:n],X[n:]; sd=Sh.std(0)+1e-6; mu=Sh.mean(0)
base=places(Q-Q.mean(0),Sh,sd,mu); d=tell("as registered",base)
print("kinds with own ahead:",(d<0).sum(),"of 12; per kind factor",{k:round(float(10**x),3) for k,x in zip(K,d)})
flips=np.array(list(I.product((1,-1),repeat=12)))@d/12; print("exact sign turning of kinds: one-sided p",np.mean(flips<=d.mean()+1e-12))
b=np.array([d[rng.integers(0,12,12)].mean() for _ in range(20000)]); print("kinds drawn anew, factor 95%%: %.3f %.3f"%tuple(10**np.quantile(b,[.025,.975]))," leave one kind out, upper ends",[T(np.delete(d,i)) for i in np.argsort(d)[:2]])
L=np.log10(base[:,:P]); z=[]                       # stories dealt to kinds anew
for _ in range(20000): z.append(con(L,rng.permutation(n)).mean())
z=np.array(z); print("stories dealt anew to kinds: mean factor %.3f, 95%% %.3f..%.3f, as good as seen %.5f"%(10**z.mean(),*10**np.quantile(z,[.025,.975]),np.mean(z<=d.mean())))
loo=np.stack([Q[i]-np.delete(Q,i,0).mean(0) for i in range(n)]); print("leave-one-out centre gives the same places:",(places(loo,Sh,sd,mu)==base).all(),"(it is 12/11 times the same vector)")
for m in (3,6):                                   # centre from m other stories drawn by lot, 40 draws
    r=[]; mids=[]; oth=[]
    for _ in range(40): q=np.stack([Q[i]-Q[rng.choice(np.delete(np.arange(n),i),m,False)].mean(0) for i in range(n)]); p=places(q,Sh,sd,mu)[:,:P]; r.append(con(np.log10(p)).mean()); mids.append(np.median(p[own])); oth.append(np.median(p[~own]))
    print(f"centre = mean of {m} other stories by lot: factor {10**np.mean(r):.3f} (from {10**min(r):.3f} to {10**max(r):.3f}); own mid {np.mean(mids):.0f}, other mid {np.mean(oth):.0f}")
try:
    U=np.load(D+"shelf1/shelf.npy",mmap_mode="r"); print("SHELF1 states",U.shape)
    KEEP=[0,8,15,22,29,36,42,43]
    if U.shape[1]==len(KEEP): c=U[:,KEEP.index(29)].astype(float).mean(0); tell("stories centred on the 192 stories of SHELF1",places(Q-c,Sh,sd,mu))
except Exception as e: print("SHELF1 centre not usable",e)
Y=np.load(D+"hole1/far_states.npy"); print("far states",Y.shape)
al=X; tell("one centre for all texts (SHELF1's own way)",places(Q-al.mean(0),Sh,al.std(0)+1e-6,al.mean(0)))
q=places(Q-mu,Sh,sd,mu); tell("both minus the shelf's mean (pays2)",q); print("  places of the 38 notes, uncentred: share at place 1:",np.mean(q[:,:P]==1).round(3),"largest",q[:,:P].max(),"own largest",q[:,:P][own].max())
notes=Sh[:P]; Sh2=Sh.copy(); Sh2[:P]=notes-notes.mean(0)+mu; tell("notes also freed from what all notes share",places(Q-Q.mean(0),Sh2,sd,mu))
# A4: stories as units
zi=[K.index(k) for k in ("order",)*3+("land",)+("fund",)*4]; G=np.log(base[:,P:]); grp=np.array([0,0,0,1,2,2,2,2]); st=G[zi,np.arange(8)].mean(); hit=(base[zi,np.arange(P,P+8)]<=100).sum(); A=B=C=t=0; st3=np.mean([G[zi,np.arange(8)][grp==g].mean() for g in range(3)])
for a in I.permutations(range(n),3):
    w=np.array(a)[grp]; g=G[w,np.arange(8)]; t+=1; A+=g.mean()<=st+1e-12; B+=(g<=np.log(100)).sum()>=hit; C+=np.mean([g[grp==h].mean() for h in range(3)])<=st3+1e-12
print(f"A4 stories dealt anew to the 8 passages ({t} ways): geometric mean {np.exp(st):.0f} as good {A/t:.3f}; {hit} or more in the first 100: {B/t:.3f}; three stories equal weight ({np.exp(st3):.0f}): {C/t:.3f}; per story",[round(float(np.exp(G[zi,np.arange(8)][grp==g].mean()))) for g in range(3)])
# C
def six(M,kind=None): 
    k=nk if kind is None else kind[nk]; return np.array([(M[k[j]]>M[k[j],j]).sum()<6 for j in range(P)])
Yk=[0,8,15,22,29,36,42,43]; y=Y[:,Yk.index(29)].astype(float); s=y.std(0)+1e-6; M=unit((y[:n]-y[:n].mean(0))/s)@unit((y[n:]-y[n:].mean(0))/s).T; h=six(M); print("C step 29:",h.sum(),"of",P,h.mean().round(3))
np.save(D+"review_shelf4/c29.npy",M); pr=np.array([six(M,rng.permutation(n)).mean() for _ in range(20000)]); print("C stories dealt anew: mean %.3f, 97.5%% %.3f, as good %.5f"%(pr.mean(),np.quantile(pr,.975),np.mean(pr>=h.mean())))
json.dump(h.tolist(),open(D+"review_shelf4/c29_hits.json","w"))
