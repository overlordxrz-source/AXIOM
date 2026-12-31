"""Check 4: a learned chooser. Sees statements and places; trained on needed facts of SEEN files only.   learned.py cv | test"""
from lib import *
import sys,time,torch,torch.nn as nn, scipy.sparse.linalg as sl
torch.set_num_threads(6); T=10; w=World(); w.B=w.band(w.X); sf=np.array(sorted(seenfiles(w))); W=w.W; N=w.N
def nz(X): return (sp.diags(1/np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel()+1e-9))@X).tocsr().astype(np.float32)
bands=[w.B, w.band(nz(w.S@sp.diags(w.idf**2.5))), w.band(nz(w.S.astype(np.float32)))]
u,s,vt=sl.svds(w.X.astype(np.float64),k=100,random_state=0); E=(u*s); E/=np.linalg.norm(E,axis=1,keepdims=True)+1e-9; bands.append(w.band(E.astype(np.float32)))
raw_=(w.S@sp.diags(np.sqrt(w.idf))).tocsr().astype(np.float32); bands.append(np.log1p(w.band(raw_)))   # size of what is shared, not normalised
nb=len(bands); sz=np.log1p(np.diff(w.S.indptr)).astype(np.float32); mxi=np.array([w.idf[w.S.indices[w.S.indptr[i]:w.S.indptr[i+1]]].max() if w.S.indptr[i+1]>w.S.indptr[i] else 0 for i in range(N)],np.float32)
beg=np.searchsorted(w.mod,w.mod,"left"); end=np.searchsorted(w.mod,w.mod,"right"); rel=((np.arange(N)-beg)/(end-beg)).astype(np.float32); fl=np.log1p(end-beg).astype(np.float32); pos=np.arange(W)
class State:
    def __init__(s,a,mask):
        s.a=a; s.g=[]; s.left=mask.copy(); s.c=a+1+pos; s.st=np.stack([b[a,1:] for b in bands]); s.sum=s.st.copy(); s.mx=s.st.copy(); s.last=s.st.copy(); s.d=pos+1.; s.samef=(w.mod[s.c]==w.mod[a]).astype(np.float32); s.nf=s.samef.copy()
        s.const=np.stack([np.log(pos+1.),s.samef,sz[s.c],np.full(W,sz[a]),mxi[s.c],rel[s.c],np.full(W,rel[a]),fl[s.c],np.full(W,fl[a]),np.abs(rel[s.c]-rel[a]),*[(w.fam[s.c]==q)*1. for q in range(3)]])
    def feats(s):
        k=len(s.g)+1; me=s.sum/k; top=np.where(s.left,me,-1).max(1,keepdims=True)
        return np.concatenate([s.st,me,s.mx,s.last,me-top,s.const,np.log(s.d)[None],(1/(1+s.d/5))[None],(s.nf/k)[None],np.full((1,W),k/10.),np.full((1,W),max(s.g,default=-1)/1000.)]).T.astype(np.float32)
    def add(s,j):
        s.left[j]=False; s.g.append(j); s.last=np.stack([w.like(s.a,j,b) for b in bands]); s.sum=s.sum+s.last; s.mx=np.maximum(s.mx,s.last); s.d=np.minimum(s.d,np.abs(pos-j)); s.nf=s.nf+(w.mod[s.c]==w.mod[s.a+1+j])
    def group(s): return np.r_[s.a,s.a+1+np.array(s.g,int)]
def net(d): return nn.Sequential(nn.Linear(d,96),nn.GELU(),nn.Linear(96,96),nn.GELU(),nn.Linear(96,1))
class Model:
    def __init__(s,nets,mu,sd): s.n,s.mu,s.sd=nets,mu,sd
    def __call__(s,X):
        with torch.no_grad(): x=torch.from_numpy((X-s.mu)/s.sd); return sum(q(x)[:,0] for q in s.n).numpy()
def roll(A,mask,model,rng=None,collect=0,batch=150):
    G=[];rows=[]
    for q in range(0,len(A),batch):
        S=[State(a,mask(a)) for a in A[q:q+batch]]; have=[]
        if collect:
            for x in S: h=np.zeros(w.F.shape[1],np.float32); h[w.need[x.a]]=1; have.append(h)
            how=rng.random(len(S))
        for step in range(T-1):
            Fe=[x.feats() for x in S]; p=model(np.concatenate(Fe)).reshape(len(S),W) if model else None
            for i,x in enumerate(S):
                t=(lambda: x.sum[0]/(step+1)+.2/(1+x.d/5)); sc=p[i] if model and (not collect or how[i]<.7) else (t() if not collect or how[i]<.85 else -x.d+0)
                sc=np.where(x.left,sc,-1e9)
                if collect:
                    L=np.flatnonzero(x.left); pick=np.unique(np.r_[np.argsort(-sc)[:12],np.argsort(np.where(x.left,x.d,1e9))[:8],np.argsort(-np.where(x.left,t(),-9))[:8],rng.choice(L,min(len(L),collect),replace=False)]); pick=pick[x.left[pick]]
                    Fc=w.F[x.a+1+pick]; cov=Fc@have[i]; rows.append((Fe[i][pick],cov,w.k[x.a+1+pick],np.full(len(pick),x.a)))
                    j=int(sc.argmax()) if rng.random()<.85 else int(rng.choice(pick))
                    have[i][w.need[x.a+1+j]]=1
                else: j=int(sc.argmax())
                x.add(j)
        G+=[x.group() for x in S]
    return (G,[np.concatenate([r[i] for r in rows]) for i in range(4)]) if collect else G
def fit(D,target,ep,seeds=1):
    X,cov,k,a=D; y={"part":cov/k,"count":np.clip(cov-.3*k,-3,5)}[target].astype(np.float32); mu,sd=X.mean(0),X.std(0)+1e-3; x=torch.from_numpy((X-mu)/sd); y=torch.from_numpy(y); nets=[]
    for sd_ in range(seeds):
        torch.manual_seed(sd_); m=net(X.shape[1]); st=ep*(len(X)//4096); o=torch.optim.AdamW(m.parameters(),2e-3,weight_decay=.05); sch=torch.optim.lr_scheduler.OneCycleLR(o,3e-3,total_steps=st+1); g=torch.Generator().manual_seed(sd_)
        for i in range(st): b=torch.randint(0,len(X),(4096,),generator=g); l=((m(x[b])[:,0]-y[b])**2).mean(); o.zero_grad(); l.backward(); o.step(); sch.step()
        nets.append(m.eval())
    return Model(nets,mu,sd)
def train(files,target,ep,seeds,nst,seed=0):
    rng=np.random.default_rng(seed); inn=np.isin(w.mod,files); mask=lambda a: inn[a+1:a+1+W]
    A=np.flatnonzero(inn[:N-W]); A=np.array([a for a in A if mask(a).sum()>=30]); pr=rng.permutation(A)[:nst]
    _,D=roll(pr,mask,None,rng,16); m=fit(D,target,ep)
    _,D2=roll(rng.permutation(A)[:nst],mask,m,rng,16); D=[np.concatenate([p,q]) for p,q in zip(D,D2)]; assert inn[D[3]].all()
    return fit(D,target,ep,seeds)
if __name__=="__main__":
    if sys.argv[1]=="cv":
        fo=np.random.default_rng(11).permutation(len(sf))%3; res={}
        for h in range(3):
            fi,va=sf[fo!=h],sf[fo==h]; iv=np.isin(w.mod,sf); mask=lambda a: iv[a+1:a+1+W]
            A=np.array([a for a in np.flatnonzero(np.isin(w.mod,va)[:N-W]) if mask(a).sum()>=30]); A=np.random.default_rng(h).permutation(A)[:700]
            put=lambda k,G: res.setdefault(k,[]).extend((w.mod[g[0]],w.overlap(g)) for g in G)
            put("file order",[np.r_[a,a+1+np.flatnonzero(mask(a))[:9]] for a in A]); put("all-knowing",[w.oracle(a,T,mask=mask(a)) for a in A]); put("grown",[w.grown(a,T,mask=mask(a)) for a in A])
            for tg in ("part","count"):
                for ep in (2,8): t=time.time(); m=train(fi,tg,ep,1,1200); put(f"learned {tg} {ep}",roll(A,mask,m)); print(h,tg,ep,round(time.time()-t),"s",np.mean([x[1] for x in res[f'learned {tg} {ep}'][-len(A):]]).round(3),flush=True)
        M=np.array([x[0] for x in res["file order"]]); V={k:np.array([x[1] for x in v]) for k,v in res.items()}
        for k,v in V.items(): print(f"{k:20} {v.mean():.3f} share {f(boot(M,v-V['file order'],V['all-knowing']-V['file order']))}")
    else:
        tg,ep=sys.argv[2],int(sys.argv[3]); m=train(sf,tg,ep,3,2500); A=starts(w); full=lambda a: np.ones(W,bool); G=roll(A,full,m); g0=[w.grown(a,T) for a in A]
        rng=np.random.default_rng(1); lot=[]
        for a in A: own=np.arange(a+1,min(end[a],a+1001)); lot.append(w.overlap(np.r_[a,rng.choice(own,9,replace=False)]) if len(own)>=9 else w.overlap(w.order(a,T)))
        V={"file order":[w.overlap(w.order(a,T)) for a in A],"all-knowing":[w.overlap(w.oracle(a,T)) for a in A],"grown":[w.overlap(g) for g in g0],"learned":[w.overlap(g) for g in G],"by lot in the file":lot,"better all-knowing":[w.overlap(w.oracle(a,T,"ratio",20)) for a in A]}
        V={k:np.array(v) for k,v in V.items()}; table(w,A,V); M=w.mod[A]; ro=V["all-knowing"]-V["file order"]; d=V["learned"]-V["grown"]
        print("learned minus grown",f(boot(M,d)),"in shares",f(boot(M,d,ro))); print("learned minus order",f(boot(M,V["learned"]-V["file order"]))); print("order's part of (learned - lot in the file)",f(boot(M,V["file order"]-lot,V["learned"]-lot)),"; of (grown - lot)",f(boot(M,V["file order"]-lot,V["grown"]-lot)))
        for b in (5,10): print("blocks of",b,"files",f(boot(M,V["learned"]-V["file order"],ro,block=b)))
        for q in range(4): i=w.fam[A]==q; print("family",q,f(boot(M[i],(V["learned"]-V["file order"])[i],ro[i])))
        print("members in common with file order: learned %.2f grown %.2f of 9"%(np.mean([len(np.intersect1d(g[1:],np.arange(g[0]+1,g[0]+10))) for g in G]),np.mean([len(np.intersect1d(g[1:],np.arange(g[0]+1,g[0]+10))) for g in g0])))
        se=np.isin(w.mod,sf); print("members from seen files",np.mean([se[g[1:]].mean() for g in G]).round(3)); i=np.array([not se[g[1:]].any() for g in G]); print("groups with no member from seen files",i.sum(),f(boot(M[i],(V["learned"]-V["file order"])[i],ro[i])))
