"""Own P4. Everything through policy x pair survival on the full grid (checked against direct leaf losses in t1). argv: dir, kind(all|part), libraries, targets per library, seed"""
import sys; sys.path.insert(0,sys.argv[1]); from rv import *
kind,NL,NT,seed=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); r=np.random.default_rng(seed)
n,g=4,4; G=grid(n,g); X=G/3; lv=np.arange(4)/3; I,J=pairs(35); POL=policies(n,g); S=surv(G,g,POL).astype(np.float32); s_,c=codes(G,g); u,inv=np.unique(c,return_inverse=True); nr=len(u)
nw=lambda:r.exponential(size=n)+.05
inp=lambda keep:np.isin(I,keep)&np.isin(J,keep)
def losses(d,M,which=None):  # loss of policies on lists M(pair mask)
    k=np.flatnonzero(M&(d>0)); A=S[:,k] if which is None else S[which][:,k]
    return (A*d[k]).max(1) if len(k) else np.zeros(A.shape[0])
idx={p:i for i,p in enumerate(POL)}
def branchwise(d,keep):
    """subgame-perfect two-read policy, ties to the lowest index, like a sensible solver"""
    M=inp(keep); best=None
    for q in range(n):
        p=[];v=0
        for z in range(g):
            m=M&(G[I,q]==z)&(G[J,q]==z)
            o=[(d[m&(G[I,k]==G[J,k])].max(initial=0),k) for k in range(n) if k!=q]; b=min(o); p.append(b[1]); v=max(v,b[0])
        if best is None or v<best[0]-1e-12: best=(v,idx[(q,tuple(p))])
    return best
def rowt(d,M): W=np.zeros(nr); np.maximum.at(W,inv[M],d[M]); return W
def inversion(Ws,Wt,rows):
    a=np.r_[Ws[rows],0];b=np.r_[Wt[rows],0]
    o=np.argsort(a,kind='stable'); a=a[o]; b=b[o]; suf=np.minimum.accumulate(b[::-1])[::-1]
    return max(0,(b-suf[np.searchsorted(a,a-1e-12)]).max())
names=['general','trial','trial+gen','inv','inv+gen','redealt','redealt+gen','trial+inv','weights','random','solve sample','solve sample+gen','readoff λ, solve seen','readoff λ, solve all 35','V-table (leaf) +gen']
ms=(3,6,12); R={m:[] for m in ms}
for L in range(NL):
    lam=[nw() for _ in range(40)]; ds=[dpairs(X,l,lv) for l in lam]; ks=[r.choice(35,max(8,int(r.uniform(.3,1)*35)),False) for _ in lam]; Ms=[inp(k) for k in ks]
    pol=np.array([branchwise(d,k)[1] for d,k in zip(ds,ks)]); LT=[rowt(d,M) for d,M in zip(ds,Ms)]
    lossmat=np.array([losses(d,M,pol)/d[M].max() for d,M in zip(ds,Ms)]); gen=np.array([np.delete(lossmat[:,j],j).mean() for j in range(40)]); per=r.permutation(40)
    LN=np.array([l/l.sum() for l in lam]); block={m:[] for m in ms}
    for _ in range(NT):
        l=nw(); d=dpairs(X,l,lv); keep=np.arange(35) if kind=='all' else np.sort(r.choice(35,max(8,int(r.uniform(.4,.9)*35)),False)); M=inp(keep); full=losses(d,M); opt=full.min(); top=d[M].max(); ex=(full[pol]-opt)/top; dist=abs(LN-l/l.sum()).sum(1); exall=(full-opt)/top
        solveall=exall[branchwise(d,np.arange(35))[1]]
        for m in ms:
            k=r.choice(keep,min(m,len(keep)),False); Mk=inp(k); tr=losses(d,Mk,pol); W=rowt(d,Mk); rows=np.unique(inv[Mk]); iv=np.array([inversion(w,W,rows) for w in LT]); red=iv[per]
            best=lambda *K:ex[min(range(40),key=lambda z:tuple(round(float(a[z]),9) for a in K))]; tie=lambda v:ex[v<=v.min()+1e-9].mean()
            ss=losses(d,Mk); smp=np.flatnonzero(ss<=ss.min()+1e-9)
            block[m].append([best(gen),tie(tr),best(tr,gen),tie(iv),best(iv,gen),tie(red),best(red,gen),best(tr+iv,gen),best(dist),ex.mean(),exall[branchwise(d,k)[1]],exall[smp].mean(),exall[branchwise(d,k)[1]],solveall,0])
    for m in ms: R[m].append(np.array(block[m]))
for m in ms:
    a=np.concatenate(R[m]); lib=np.array([b.mean(0) for b in R[m]]); print(f'{kind} seen {m}: '+' | '.join(f'{x} {v:.3f}' for x,v in zip(names[:-1],a.mean(0))))
    def ci(x,y): z=lib[:,x]-lib[:,y]; return f'{names[x]} minus {names[y]} {z.mean():+.4f} +- {1.96*z.std(ddof=1)/np.sqrt(len(z)):.4f} (better in {np.mean(z>0):.0%} of libraries)'
    print('    '+' ; '.join(ci(*z) for z in ((0,4),(2,4),(6,4),(8,4),(0,3),(7,4))),flush=True)
