import sys; sys.path.insert(0,sys.argv[1]); from own import *
# predictions: plain true-none 12-14; cosine similar; full whitening <4
F=blind.FAMILIES; K=list(F)
def wh(u,eps):  # per-side whitening from that side's own pool; eps: ridge as share of mean variance (inf = plain)
    m=u.mean(0); C=np.cov((u-m).T); w,V=np.linalg.eigh(C); return lambda z:(z-m)@V/np.sqrt(np.maximum(w,0)+eps*w.mean())@V.T
def top(u,k):
    m=u.mean(0); V=np.linalg.svd(u-m,full_matrices=False)[2][:k].T; return lambda z:(z-m)@V
DI={'plain':lambda ui,uj:(lambda z:z,)*2,'centred':lambda ui,uj:(lambda z:z-ui.mean(0),lambda z:z-uj.mean(0)),'cosine':lambda ui,uj:tuple((lambda z,m=u.mean(0):(z-m)/np.linalg.norm(z-m,axis=1,keepdims=True)) for u in(ui,uj)),
 'white eps1':lambda ui,uj:(wh(ui,1.),wh(uj,1.)),'white eps.1':lambda ui,uj:(wh(ui,.1),wh(uj,.1)),'white eps.01':lambda ui,uj:(wh(ui,.01),wh(uj,.01)),'white full':lambda ui,uj:(wh(ui,1e-4),wh(uj,1e-4)),
 'joint white eps.1':lambda ui,uj:(wh(np.r_[ui,uj],.1),)*2,'joint white full':lambda ui,uj:(wh(np.r_[ui,uj],1e-4),)*2,
 'neg control':None}
R={}
for s in range(6):
    nets={n:load(f'results/X14/net/{s}_{n}.pt') for n in('true','none','same','met')}; nets['ref']=load(f'results/X12/net/{s}_true.pt'); torch.manual_seed(9000+s); nets['untrained']=E.Phi().eval(); ev={}
    for i in range(12):
        for j in range(i):
            r=np.random.default_rng([555,s,i,j]); a,b=(i,j) if r.random()<.5 else(j,i); I,J=Sur(F[K[a]](r),r,orient(r)),Sur(F[K[b]](r),r,orient(r)); x=pop(r,128); zi,zj=I(x),J(x); pm=r.permutation(128)
            for n,net in nets.items():
                pi,ui=np.split(phi(net,np.r_[zi,I.U],I.U),[128]); pj,uj=np.split(phi(net,np.r_[zj,J.U],J.U),[128]); ev.setdefault((n,'pr'),[]).append(np.mean([(lambda w:w.sum()**2/(w**2).sum())(np.linalg.eigvalsh(np.cov(u.T))) for u in(ui,uj)]))
                for d,f in DI.items():
                    if f is None: v=rank(pi,pj[pm]).mean()
                    else: g,h=f(ui,uj); v=rank(g(pi),h(pj)).mean()
                    R.setdefault((n,d),np.zeros((6,12,12)))[s,i,j]=v
    print(s,{n:round(float(np.mean(v)),1) for (n,_),v in ev.items()},'effective dims',flush=True)
iu=np.tril_indices(12,-1); m={k:v[:,iu[0],iu[1]].mean(1) for k,v in R.items()}
for d in DI: print(f'{d:18s}',{n:round(m[n,d].mean(),1) for n in nets},'true-none',ci(m['true',d]-m['none',d]),'| ref-none',ci(m['ref',d]-m['none',d]),'| true-ref',ci(m['true',d]-m['ref',d]))
