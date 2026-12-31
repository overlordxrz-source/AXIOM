"""Review of GROUPS1: own code. Bands: B[i,k] = likeness of problem i and i+k."""
import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ.setdefault(v,"6")
import numpy as np, scipy.sparse as sp, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[3]
z=dict(np.load(ROOT/"results/X18/record.npz")); n=len(z["fam"])
def raw(v,p):
    r=np.repeat(np.arange(n),np.diff(p)); m=sp.coo_matrix((np.ones(len(v),np.float32),(r,v)),shape=(n,max(int(v.max())+1,n))).tocsr(); m.data[:]=1; return m
S0,D0=raw(z["S"],z["Sp"]),raw(z["D"],z["Dp"])
files_all=None
class World:
    def __init__(s,W=1000,rare=100,keep=None,Dm=None):
        D=D0 if Dm is None else Dm
        use=np.bincount(D.indices,minlength=n); cols=np.flatnonzero((use>=1)&(use<=rare)); F=D[:,cols].tocsr(); s.cols=cols
        ok=(np.diff(F.indptr)>=1)&~z["copy"]
        s.P0=np.flatnonzero(ok)          # the registered pool
        if keep is not None: ok&=keep
        s.P=np.flatnonzero(ok); s.F=F[s.P]; s.S=S0[s.P]; s.mod=z["mod"][s.P]; s.fam=z["fam"][s.P]; s.N=len(s.P); s.W=W
        df=np.bincount(s.S.indices,minlength=s.S.shape[1]); s.idf=np.log(s.N/np.maximum(df,1)); s.df=df
        X=s.S@sp.diags(s.idf); nr=np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel()+1e-9); s.X=(sp.diags(1/nr)@X).tocsr().astype(np.float32)
        s.k=np.diff(s.F.indptr); s.need=[s.F.indices[s.F.indptr[i]:s.F.indptr[i+1]] for i in range(s.N)]
        s.B=None
    def band(s,X):
        N,W=s.N,s.W; B=np.zeros((N,W+1),np.float32); st=500; dense=not sp.issparse(X)
        for a in range(0,N,st):
            b=min(N,a+st); e=min(N,b+W); G=X[a:b]@X[a:e].T; G=G if dense else G.toarray()
            for i in range(a,b): r=G[i-a,i-a:i-a+W+1]; B[i,:len(r)]=r
        return B
    def like(s,a,j,B=None):   # likeness of candidate a+1+j to all of a+1..a+W
        B=s.B if B is None else B; m=a+1+j; out=np.empty(s.W,np.float32); out[j:]=B[m,:s.W-j]
        if j: i=np.arange(a+1,m); out[:j]=B[i,m-i]
        return out
    def overlap(s,g): u=np.concatenate([s.need[i] for i in g]); return 1-len(np.unique(u))/len(u)
    def order(s,a,T): return np.arange(a,a+T)
    def grown(s,a,T,b=.2,mask=None):
        tot=s.B[a,1:].copy(); left=np.ones(s.W,bool) if mask is None else mask.copy(); g=[]; pos=np.arange(s.W); dist=pos+1.
        for k in range(T-1):
            j=int(np.where(left,tot/(k+1)+b/(1+dist/5),-9).argmax()); left[j]=False; g.append(j); tot=tot+s.like(a,j); dist=np.minimum(dist,np.abs(pos-j))
        return np.r_[a,a+1+np.array(g)]
    def start(s,a,T): return np.r_[a,a+1+np.argsort(-s.B[a,1:],kind="stable")[:T-1]]
    def oracle(s,a,T,mode="share",swaps=0,mask=None):
        Fc=s.F[a+1:a+1+s.W]; k=s.k[a+1:a+1+s.W]; cnt=np.zeros(s.F.shape[1],np.float32); cnt[s.need[a]]=1; g=[]; left=np.ones(len(k),bool) if mask is None else mask.copy(); tot=s.k[a]
        for _ in range(T-1):
            c=Fc@(cnt>0).astype(np.float32); U=(cnt>0).sum()
            v=c/k+1e-3*c if mode=="share" else 1-(U+k-c)/(tot+k)
            j=int(np.where(left,v,-9).argmax()); left[j]=False; g.append(j); cnt[s.need[a+1+j]]+=1; tot+=k[j]
        for _ in range(swaps):   # change one member for the best other one, until nothing improves
            best=False
            for q in range(len(g)):
                o=g[q]; cnt[s.need[a+1+o]]-=1; t=tot-k[o]; left[o]=True
                c=Fc@(cnt>0).astype(np.float32); U=(cnt>0).sum(); v=np.where(left,1-(U+k-c)/(t+k),-9); j=int(v.argmax())
                if v[j]<=v[o]+1e-7: j=o
                else: best=True
                g[q]=j; left[j]=False; cnt[s.need[a+1+j]]+=1; tot=t+k[j]
            if not best: break
        return np.r_[a,a+1+np.array(g)]
def seenfiles(w): return set(np.unique(z["mod"][w.P0])[::4])
def starts(w):    # the very same start problems as run.py fresh (only for the registered pool)
    rng=np.random.default_rng(20270101); se=np.isin(w.mod,list(seenfiles(w))); A=np.flatnonzero(~se[:w.N-w.W]); return A[rng.permutation(len(A))[:3000]]
def boot(M,num,den=None,R=5000,seed=5,block=1):
    ms,ix=np.unique(M,return_inverse=True); ix=ix//block; K=ix.max()+1; den=np.ones(len(M)) if den is None else den
    e=np.bincount(ix,num,K); d=np.bincount(ix,den,K); I=np.random.default_rng(seed).integers(0,K,(R,K)); b=e[I].sum(1)/d[I].sum(1)
    return e.sum()/d.sum(),np.quantile(b,.025),np.quantile(b,.975)
f=lambda t:"%+.3f [%+.3f, %+.3f]"%t
def table(w,A,V,base="file order",top="all-knowing",block=1):
    M=w.mod[A]
    for k,v in V.items(): v=np.array(v); print(f"{k:34} {v.mean():.3f}  share {f(boot(M,v-V[base],np.array(V[top])-V[base],block=block))}")
