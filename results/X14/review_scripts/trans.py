import sys,time; sys.path.insert(0,sys.argv[1]); from own import *
sys.path.insert(0,'experiments/x14'); from test14 import conventional,comps,Frame,gw,krr,lift,learn,unit
T=sys.argv[1]; seeds=[int(c) for c in sys.argv[2]]; F=blind.FAMILIES; K=list(F); RU=np.load(T+'/rules.npz'); XB=list(E.blind().RULES.values())
def val(s,x): return np.c_[E.kmany(torch.tensor(RU[f'new{s}']),x),E.kmany(torch.tensor(RU[f'old{s}']),x),E.kmany(torch.tensor(RU[f'far{s}']),x),np.stack([k(x) for k in XB],1)]
def pref(A,Y,B):  # own learner: Gaussian-kernel preference regression, width and penalty by leave-one-out per rule
    c=len(A)//2; n=len(B)//2; m=np.median(((A[:,None]-A[None])**2).sum(-1))+1e-9; best=np.full(Y.shape[1],9e9); out=np.zeros((n,Y.shape[1]))
    for g in(.1,.3,1.,3.):
        k=lambda a,b:np.exp(-g*((a[:,None]-b[None])**2).sum(-1)/m); d=lambda P,Q,n1,n2:(lambda M:M[:n1,:n2]-M[:n1,n2:]-M[n1:,:n2]+M[n1:,n2:])(k(P,Q)); KK,KB=d(A,A,c,c),d(B,A,n,c)
        for l in(1e-3,1e-2,1e-1,1.,10.):
            Q=np.linalg.inv(KK+l*np.eye(c)); al=Q@Y; e=((al/np.diag(Q)[:,None])**2).mean(0); b=e<best; best[b]=e[b]; out[:,b]=(KB@al)[:,b]
    return out
# linear metric from pairs of TRAINED kinds
def metric(net,s):
    W=[];A=[]
    for t in range(80):
        r=np.random.default_rng([558,s,t]); a,b=r.integers(16,size=2); I,J=Sur(KINDS[NAMES[a]](r),r,orient(r)),Sur(KINDS[NAMES[b]](r),r,orient(r)); x=pop(r,64); p,q=phi(net,I(x),I.U),phi(net,J(x),J.U); W.append(p-q); A.append(np.r_[p,q])
    W=np.concatenate(W); A=np.concatenate(A); Sw=W.T@W/len(W)/2; St=np.cov(A.T); w,V=np.linalg.eigh(Sw+1e-3*np.trace(Sw)/32*np.eye(32)); M=V/np.sqrt(w); u,X=np.linalg.eigh(M.T@St@M); k=u.argsort()[::-1]; P=M@X[:,k]; lam=u[k]; return lambda z:z@P*np.sqrt(np.maximum(1-1/np.maximum(lam,1.),0))
import json
res=[]
for s in seeds:
    nets={n:load(f'results/X14/net/{s}_{n}.pt') for n in('true','none','same')}; nets['ref']=load(f'results/X12/net/{s}_true.pt'); ME={n:metric(q,s) for n,q in nets.items()}; t0=time.time()
    for i in range(12):
        for j in range(i):
            r=np.random.default_rng([559,s,i,j]); a,b=(i,j) if r.random()<.5 else(j,i); I,J=Sur(F[K[a]](r),r,orient(r)),Sur(F[K[b]](r),r,orient(r)); x,xa,xb=pop(r,64),pop(r,128),pop(r,400); ZI,ZJ=I(np.r_[x,xa]),J(np.r_[x,xb])
            d=conventional(I,J,ZI,ZJ,r); d={k:unit(*v) for k,v in d.items()}; rv=conventional(J,I,ZJ,ZI,r); rv={k:unit(v[1],v[0]) for k,v in rv.items()}
            cat=lambda *v:(np.concatenate([q[0] for q in v],1),np.concatenate([q[1] for q in v],1))
            D={'gw':d['gw'],'isomap':d['isomap'],'pca':d['pca'],'gw both ways':cat(d['gw'],rv['gw']),'gw+isomap+pca both':cat(d['gw'],rv['gw'],d['isomap'],rv['isomap'],d['pca'],rv['pca'])}
            for n,q in nets.items(): pi,pj=phi(q,ZI,I.U),phi(q,ZJ,J.U); D[n]=unit(pi,pj); D[n+' metric']=unit(ME[n](pi),ME[n](pj))
            D['true attributes']=unit(np.r_[x,xa],np.r_[x,xb]); va,vb=val(s,xa),val(s,xb); Y=np.where(va[:64]<va[64:],1.,-1.); Z=vb[:200]<vb[200:]; e={}
            for n,(p,q) in D.items():
                l1=(learn(lift(p[64:])[:64]-lift(p[64:])[64:],Y,lift(q[64:])[:200]-lift(q[64:])[200:])>0)==Z; l2=(pref(p[64:],Y,q[64:])>0)==Z
                e[n]=[rank(p[:64],q[:64]).mean()]+[100*l[:,10*g:10*g+10].mean() for l in(l1,l2) for g in range(4)]
            res.append((s,i,j,{k:[float(z) for z in v] for k,v in e.items()}))
    print(s,round(time.time()-t0),flush=True)
json.dump(res,open(f'{T}/trans_{sys.argv[2]}.json','w'))
