"""Second learned chooser: registered score + learned correction, relative inputs only.   learned2.py cv | test KIND EPOCHS"""
import sys; MODE=sys.argv[1:]
from learned import *
class St2(State):
    def feats(s):
        k=len(s.g)+1; me=s.sum/k; top=np.where(s.left,me,-1).max(1,keepdims=True); d=np.maximum(s.d,.5); a=s.a; reg=me[0]+.2/(1+s.d/5)
        return np.concatenate([reg[None],s.st,me,s.mx,s.last,me-top,s.samef[None],np.abs(rel[s.c]-rel[a])[None],np.log(pos+1.)[None],np.log(d)[None],(1/(1+s.d/5))[None],(1/(1+s.d))[None],(s.nf/k)[None],(sz[s.c]-sz[a])[None],(mxi[s.c]-mxi[a])[None],np.full((1,W),k/10.)]).T.astype(np.float32)
class Res:
    def __init__(s,n,mu,sd): s.n,s.mu,s.sd=n,mu,sd
    def __call__(s,X):
        with torch.no_grad(): x=torch.from_numpy(X); return (x[:,0]*10+sum(q((x-s.mu)/s.sd)[:,0] for q in s.n)/len(s.n)).numpy()/10
def roll2(A,mask,model,rng=None,collect=0,batch=150):
    G=[];R=[]
    for q in range(0,len(A),batch):
        S=[St2(a,mask(a)) for a in A[q:q+batch]]; have=[]
        for x in S: h=np.zeros(w.F.shape[1],np.float32); h[w.need[x.a]]=1; have.append(h)
        for step in range(T-1):
            Fe=[x.feats() for x in S]; p=model(np.concatenate(Fe)).reshape(len(S),W) if model else np.stack([f_[:,0] for f_ in Fe])
            for i,x in enumerate(S):
                sc=np.where(x.left,p[i],-1e9); j=int(sc.argmax())
                if collect:
                    L=np.flatnonzero(x.left); near=np.argsort(np.where(x.left,x.d,1e9))[:8]; old=np.argsort(-np.where(x.left,Fe[i][:,0],-9))[:12]; pick=np.unique(np.r_[np.argsort(-sc)[:20],near,old,rng.choice(L,min(len(L),collect),replace=False)]); pick=pick[x.left[pick]]; pick=rng.permutation(pick)[:48]
                    Fc=w.F[x.a+1+pick]; part=(Fc@have[i])/w.k[x.a+1+pick]; pad=48-len(pick); R.append((np.pad(Fe[i][pick],((0,pad),(0,0))),np.pad(part,(0,pad)),np.arange(48)<len(pick),x.a))
                    if rng.random()<.15: j=int(rng.choice(pick))
                    have[i][w.need[x.a+1+j]]=1
                x.add(j)
        G+=[x.group() for x in S]
    return (G,R) if collect else G
def fit2(R,kind,ep,seeds):
    X=np.stack([r[0] for r in R]); y=torch.from_numpy(np.stack([r[1] for r in R]).astype(np.float32)); mk=torch.from_numpy(np.stack([r[2] for r in R])); a=np.array([r[3] for r in R]); fz=np.bincount(w.mod[a],minlength=w.mod.max()+1)[w.mod[a]]; wt=torch.from_numpy((fz**-.5/np.mean(fz**-.5)).astype(np.float32))
    v=X.reshape(-1,X.shape[2])[mk.numpy().ravel()]; mu,sd=torch.from_numpy(v.mean(0)),torch.from_numpy(v.std(0)+1e-3); X=torch.from_numpy(X); d=X.shape[2]; nets=[]
    for s_ in range(seeds):
        torch.manual_seed(s_); m=nn.Linear(d,1) if kind=="linear" else nn.Sequential(nn.Linear(d,32),nn.GELU(),nn.Dropout(.2),nn.Linear(32,1)); last=m if kind=="linear" else m[-1]; nn.init.zeros_(last.weight); nn.init.zeros_(last.bias)
        st=ep*(len(X)//256); o=torch.optim.AdamW(m.parameters(),1e-3,weight_decay=.1); g=torch.Generator().manual_seed(s_); m.train()
        for i in range(st):
            b=torch.randint(0,len(X),(256,),generator=g); sc=X[b][:,:,0]*10+m((X[b]-mu)/sd)[:,:,0]; pr=torch.softmax(sc.masked_fill(~mk[b],-1e9)*2,1); l=-(wt[b]*(pr*y[b]).sum(1)).mean(); o.zero_grad(); l.backward(); o.step()
        nets.append(m.eval())
    return Res(nets,mu,sd)
def data(files,nst,seed=0):
    rng=np.random.default_rng(seed); inn=np.isin(w.mod,files); mask=lambda a: inn[a+1:a+1+W]; A=np.array([a for a in np.flatnonzero(inn[:N-W]) if mask(a).sum()>=30])
    _,R=roll2(rng.permutation(A)[:nst],mask,None,rng,16); m=fit2(R,"linear",4,1); _,R2=roll2(rng.permutation(A)[:nst],mask,m,rng,16); return R+R2
VERS=[("linear",4),("linear",15),("net",4),("net",15)]
if __name__=="__main__":
    if MODE[0]=="cv":
        fo=np.random.default_rng(11).permutation(len(sf))%3; res={}
        for h in range(3):
            fi,va=sf[fo!=h],sf[fo==h]; iv=np.isin(w.mod,sf); mask=lambda a: iv[a+1:a+1+W]; A=np.array([a for a in np.flatnonzero(np.isin(w.mod,va)[:N-W]) if mask(a).sum()>=30]); A=np.random.default_rng(h).permutation(A)[:700]
            put=lambda k,G: res.setdefault(k,[]).extend((w.mod[g[0]],w.overlap(g)) for g in G)
            put("file order",[np.r_[a,a+1+np.flatnonzero(mask(a))[:9]] for a in A]); put("all-knowing",[w.oracle(a,T,mask=mask(a)) for a in A]); put("grown",[w.grown(a,T,mask=mask(a)) for a in A]); R=data(fi,1200)
            for kd,ep in VERS: put(f"{kd} {ep}",roll2(A,mask,fit2(R,kd,ep,1))); print(h,kd,ep,np.mean([x[1] for x in res[f'{kd} {ep}'][-len(A):]]).round(3),np.mean([x[1] for x in res['grown'][-len(A):]]).round(3),flush=True)
        M=np.array([x[0] for x in res["file order"]]); V={k:np.array([x[1] for x in v]) for k,v in res.items()}
        for k,v in V.items(): print(f"{k:20} {v.mean():.3f} share {f(boot(M,v-V['file order'],V['all-knowing']-V['file order']))}",flush=True)
    else:
        kd,ep=MODE[1],int(MODE[2]); R=data(sf,2500); assert np.isin(w.mod[[r[3] for r in R]],sf).all(); m=fit2(R,kd,ep,3); A=starts(w); full=lambda a: np.ones(W,bool); G=roll2(A,full,m); g0=[w.grown(a,T) for a in A]; rng=np.random.default_rng(1); lot=[]
        for a in A: own=np.arange(a+1,min(end[a],a+1001)); lot.append(w.overlap(np.r_[a,rng.choice(own,9,replace=False)]) if len(own)>=9 else w.overlap(w.order(a,T)))
        V={"file order":[w.overlap(w.order(a,T)) for a in A],"all-knowing":[w.overlap(w.oracle(a,T)) for a in A],"grown":[w.overlap(g) for g in g0],"learned":[w.overlap(g) for g in G],"by lot in the file":lot,"better all-knowing":[w.overlap(w.oracle(a,T,"ratio",20)) for a in A]}
        V={k:np.array(v) for k,v in V.items()}; print("version",kd,ep); table(w,A,V); M=w.mod[A]; ro=V["all-knowing"]-V["file order"]; d=V["learned"]-V["grown"]; gl=V["learned"]-V["file order"]; lot=V["by lot in the file"]
        print("learned minus grown",f(boot(M,d)),"in shares",f(boot(M,d,ro))); print("learned minus order",f(boot(M,gl))); print("order's part of (learned - lot in the file)",f(boot(M,V["file order"]-lot,V["learned"]-lot)),"; of (grown - lot)",f(boot(M,V["file order"]-lot,V["grown"]-lot)))
        for b in (5,10): print("blocks of",b,"files",f(boot(M,gl,ro,block=b)))
        for q in range(4): i=w.fam[A]==q; print("family",q,f(boot(M[i],gl[i],ro[i])))
        ms=np.unique(M); e=np.array([gl[M==x].sum() for x in ms]); bad=ms[np.argsort(-e)[:10]]; i=~np.isin(M,bad); print("without the 10 best files",f(boot(M[i],gl[i],ro[i])))
        same=lambda GG: np.mean([len(np.intersect1d(g[1:],np.arange(g[0]+1,g[0]+10))) for g in GG]); print("members in common with file order: learned %.2f grown %.2f of 9"%(same(G),same(g0)))
        se=np.isin(w.mod,sf); i=np.array([not se[g[1:]].any() for g in G]); print("members from seen files",np.mean([se[g[1:]].mean() for g in G]).round(3),"; groups without any",i.sum(),f(boot(M[i],gl[i],ro[i])))
