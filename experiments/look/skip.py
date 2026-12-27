"""random majority-closed sets (all solutions of conditions on pairs), and beside them general sets: is a fixed order that skips what is known as cheap as free choice?"""
import numpy as np, itertools as I, sys, random
class W:
    def __init__(s,n):
        s.n=n; s.B=np.array(list(I.product((0,1),repeat=n))); s.tern=np.array(list(I.product((0,1,2),repeat=n))); s.p3=3**np.arange(n)[::-1]; s.fits=np.array(((s.tern[:,None]==2)|(s.tern[:,None]==s.B[None])).all(2)).astype(np.float32); s.lev=(s.tern==2).sum(1)
        s.sub=np.array(list(I.product((0,1),repeat=n))); s.p2=2**np.arange(n)[::-1]; s.cells=[np.where(((s.tern<2)==(q==1)).all(1))[0] for q in s.sub]
    def cost(s,X,weights=None):
        c=(X@s.fits.T).astype(np.float64); E=np.zeros_like(c); n=s.n
        for l in range(1,n+1):
            q=np.where(s.lev==l)[0]; b=np.full((len(X),len(q)),np.inf)
            for i in range(n):
                m=s.tern[q,i]==2; z=q[m]; b[:,m]=np.minimum(b[:,m],E[:,z-2*s.p3[i]]+E[:,z-s.p3[i]])
            E[:,q]=np.where(c[:,q]>1e-12,c[:,q]+b,0)*(s._many(X)[:,q])
        G=np.zeros((len(X),len(s.sub)))
        for j in sorted(range(len(s.sub)),key=lambda j:-s.sub[j].sum()):
            o=[i for i in range(n) if not s.sub[j][i]]
            if not o: continue
            g=[]
            for i in o: z=s.cells[j]; a,b=c[:,z-2*s.p3[i]],c[:,z-s.p3[i]]; g.append(np.where((a>1e-12)&(b>1e-12),a+b,0).sum(1)+G[:,j+s.p2[i]])
            G[:,j]=np.min(g,0)
        return c[:,-1],E[:,-1],G[:,0]
    def _many(s,X):
        if getattr(s,'_x',None) is not X: s._x=X; s._m=((X>0).astype(np.float32)@s.fits.T)>1.5
        return s._m
def pairs(w,k,r):
    n=w.n; out=np.ones((k,2**n),bool)
    for a in range(k):
        for _ in range(r.randint(1,2*n)): i,j=r.sample(range(n),2); x,y=r.randint(0,1),r.randint(0,1); out[a]&=~((w.B[:,i]==x)&(w.B[:,j]==y))
    return out
if __name__=='__main__':
    n,k,seed=map(int,sys.argv[1:4]); w=W(n); r=random.Random(seed); X=pairs(w,k,r); X=X[X.sum(1)>=3]; X=np.unique(X,axis=0); N,A,G=w.cost(X.astype(np.float32)); bad=G>A+1e-6; print('n',n,'majority-kept sets',len(X),'| order+skip dearer than free choice in',bad.sum(),'| at most by',((G/A)-1).max().round(4))
    if bad.any(): i=np.where(bad)[0]; i=i[np.argmin(N[i])]; print('   smallest',int(N[i]),A[i],G[i],[''.join(map(str,b)) for b in w.B[X[i]]])
    rs=np.random.default_rng(seed); Y=rs.random((2000,2**n))<rs.random((2000,1))*.5; Y=Y[Y.sum(1)>=3]; N,A,G=w.cost(Y.astype(np.float32)); print('   sets by lot',len(Y),'dearer in',(G>A+1e-6).mean().round(3),'at most by',((G/A)-1).max().round(3))
    M=X.sum(1); r2=np.random.default_rng(seed+2); Q=np.zeros_like(X); [Q.__setitem__((a,r2.choice(2**n,M[a],replace=False)),True) for a in range(len(X))]; N,A,G=w.cost(Q.astype(np.float32)); print('   sets by lot of the SAME sizes: dearer in',(G>A+1e-6).mean().round(3),'at most by',((G/A)-1).max().round(3))
    Z=np.where(X,np.random.default_rng(seed+1).exponential(size=X.shape),0).astype(np.float32); N,A,G=w.cost(Z); print('   the same majority-kept sets, settings not equally likely: dearer in',(G>A*(1+1e-5)).mean().round(3),'at most by',((G/A)-1).max().round(3))
