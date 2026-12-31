# point 1a: other learners of |d| and d, cross-fitted. Saves scores only.
import sys,time; sys.path.insert(0,'experiments/CLOSECALL1')
import numpy as np, closejudge as J
from multiprocessing import Pool
def krr(X,Y,w,Q,s,lam):
    g=lambda A,B: np.exp(-np.maximum((A**2).sum(1)[:,None]+(B**2).sum(1)[None]-2*A@B.T,0)/(2*s*s*A.shape[1]))
    m=(w[:,None]*Y).sum(0)/w.sum(); K=g(X,X); K[np.diag_indices(len(X))]+=lam/(w/w.mean()); return m+g(Q,X)@np.linalg.solve(K,Y-m)
def boost(B,Y,w,Q,rounds=150,nu=.08):
    # stumps on 16-level traits, one target
    n,p=B.shape; m=(w*Y).sum()/w.sum(); r=Y-m; out=np.full(len(Q),m); off=np.arange(p)*16; I=(B+off).ravel(); W=np.bincount(I,np.repeat(w,p),16*p).reshape(p,16).cumsum(1)[:,:-1]; T=w.sum()
    for _ in range(rounds):
        S=np.bincount(I,np.repeat(w*r,p),16*p).reshape(p,16).cumsum(1); t=S[:,-1:]; S=S[:,:-1]
        g=S**2/(W+.05*T/14)+(t-S)**2/(T-W+.05*T/14); k=g.argmax(); a,b=divmod(k,15); L=nu*S[a,b]/(W[a,b]+.05*T/14); H=nu*(t[a,0]-S[a,b])/(T-W[a,b]+.05*T/14)
        r-=np.where(B[:,a]<=b,L,H); out+=np.where(Q[:,a]<=b,L,H)
    return out
def fits(a):
    X,B,Y,w,tr,te=a; out=[]
    for s,l in ((1.,1.),(2.,.3)): out.append(krr(X[tr],Y[tr],w[tr],X[te],s,l))
    out.append(np.stack([boost(B[tr],Y[tr,j],w[tr],B[te]) for j in range(Y.shape[1])],1)); return np.array(out)   # learner x te x targets
if __name__=='__main__':
    t0=time.time(); d,t,f,text,R=J.load('deciding'); F=np.unique(f); r=np.argsort(np.argsort(t+1e-9*np.random.default_rng(0).random(t.shape),0),0)/len(t); X=(r-.5)*3.46; B=(r*16).astype(int); Y=np.c_[np.abs(d),d]
    w=np.zeros(len(d)); 
    for g in F: w[f==g]=1/(f==g).sum()
    n=len(d); k=len(F); fi=np.searchsorted(F,f); jobs=[];key=[]
    for a in range(k):
        for b in range(a,k): jobs.append((X,B,Y,w,(fi!=a)&(fi!=b),(fi==a)|(fi==b))); key.append((a,b))
    # own kind: halves as registered, 5 folds inside; with kind marks added to the traits
    M=(fi[:,None]==np.arange(k))*3.; XK=np.c_[X,M]; BK=np.c_[B,(M>0)*15].astype(int); half=np.zeros(n,bool)
    for g in F: half[np.flatnonzero(f==g)[::2]]=True
    fold=np.random.default_rng(1).integers(0,5,n); own=[]
    for h in (0,1):
        for q in range(6): tr=(half==h)&(fold!=q); te=(half!=h) if q==5 else (half==h)&(fold==q); own.append((h,q,te)); jobs.append((XK,BK,Y,w,tr,te))
    with Pool(6) as P: res=P.map(fits,jobs,1)
    # S[l, heldout kind a, file, target]: scores made without kind a and without the file's own kind
    S=np.zeros((3,k,n,12),np.float32)
    for (a,b),z in zip(key,res):
        te=np.flatnonzero((fi==a)|(fi==b)); S[:,a,te[fi[te]==b]]=z[:,fi[te]==b]; S[:,b,te[fi[te]==a]]=z[:,fi[te]==a]
    O=np.zeros((3,2,n,12),np.float32)
    for (h,q,te),z in zip(own,res[len(key):]): O[:,h,te]=z
    np.savez(sys.argv[1],S=S,O=O,half=half); print(round(time.time()-t0),'s')
