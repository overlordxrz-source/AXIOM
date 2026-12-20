# own check, written from the description, not from the reviewer's scripts
import sys; sys.path.insert(0,'/private/tmp/claude-501/s/757690537273/scratchpad/geom/answer_lab'); import numpy as np, experiment as X
def fit(s):
    T=X.table(False); d=X.train_rows(T); P=X.init(s); m=[0*p for p in P]; v=[0*p for p in P]
    for n in range(900):
        _,G=X.loss_grad(P,d)
        for k,(p,g) in enumerate(zip(P,G)): m[k]=.9*m[k]+.1*g; v[k]=.999*v[k]+.001*g*g; p-=.015*(m[k]/(1-.9**(n+1)))/(np.sqrt(v[k]/(1-.999**(n+1)))+1e-8)
    return T,P
def panel(T,r,n=100):
    inv=[np.argwhere(T==i) for i in range(21)]; s=np.repeat(np.arange(21),n); y=s.copy(); M=[]
    for _ in range(6): e=np.array([inv[i][r.integers(len(inv[i]))] for i in s]); s=e[:,0]; M.append(e[:,1])
    return s,np.array(M[::-1]),y
def order(z,y,out,ids):
    c=t=0
    for g in range(21):
        i=ids[out[ids]==g]; a,b=np.triu_indices(len(i),1); a,b=i[a],i[b]; q=np.sign(y[a]-y[b]); c+=(np.sign(z[a]-z[b])*q).sum(); t+=abs(q).sum()
    return 50+50*c/t
def ridge(F,y,G,l): mu,sd=F.mean(0),F.std(0)+1e-9; A=(F-mu)/sd; return (G-mu)/sd@np.linalg.solve(A.T@A+l*np.eye(A.shape[1]),A.T@(y-y.mean()))
R=[]
for s in range(500,512):
    T,(E,U,W,V)=fit(s); a,m=np.where(T>=0); H1=np.tanh(E[a]@W+U[m]); ax=np.linalg.svd(H1-H1.mean(0),full_matrices=False)[2][0]; ax=ax if np.corrcoef(H1@ax,T[a,m])[0,1]>0 else -ax; res=[]
    def run(seed):
        st,M,y=panel(T,np.random.default_rng([s,seed])); h=E[st]
        for o in M: h=np.tanh(h@W+U[o])
        return h,h@V,y
    (h,L,y),(h2,L2,y2)=run(1),run(2); out=L.argmax(1); w=np.flatnonzero(out!=y); p=np.exp(L-L.max(1,keepdims=True)); p/=p.sum(1,keepdims=True); n=np.arange(21)
    best=lambda A,B: max(order(ridge(A,y2,B,l),y,out,w) for l in (1,10,100,1000))
    R.append([order(h@ax,y,out,w),order(p@n,y,out,w),order(L@(n-10.),y,out,w),best(h2,h),best(L2,L)])
R=np.array(R); print('PC1, output mean, raw-score sum, hidden probe, score probe'); print(R.mean(0).round(1)); d=R[:,3]-R[:,4]; print('hidden - score probe',d.mean().round(2),'+-',(2.2*d.std(ddof=1)/len(d)**.5).round(2),'positive',(d>0).sum(),'of',len(d)); d=R[:,0]-R[:,2]; print('PC1 - raw-score sum',d.mean().round(2),'+-',(2.2*d.std(ddof=1)/len(d)**.5).round(2))
