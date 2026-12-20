import an,numpy as np
from multiprocessing import Pool
def f(a):
    w,s=a;z=np.load(an.W0/f'{w}_{s}.npz');T=z['T'];E,U,W,V=[z[n][-1] for n in 'EUWV']
    def go(tag):
        st,mv=an.paths(T,6,s,tag);h=E[st[:,0]]
        for o in mv.T:h=np.tanh(h@W+U[o])
        return h,st,mv
    h,st,mv=go(1);hc,sc,mc=go(2);y=st[:,-1];yc=sc[:,-1].astype(float);c=lambda l:l-l.mean(1,keepdims=True);g=(h@V).argmax(1);bad=g!=y;I,J=[],[]
    for q in range(21):
        ids=np.flatnonzero(bad&(g==q));i,j=np.triu_indices(len(ids),1);I.append(ids[i]);J.append(ids[j])
    I=np.concatenate(I);J=np.concatenate(J);t=y[I]!=y[J];I,J=I[t],J[t];od=lambda v:.5+.5*(np.sign(v[I]-v[J])*np.sign(y[I]-y[J])).mean()
    O=np.eye(6);M=lambda m,n:np.concatenate([O[m[:,-k]] for k in range(1,n+1)],1) if n else np.zeros((len(m),0));R=[]
    for n in (0,1,2):
        for A,B in ((hc,h),(c(hc@V),c(h@V)),(hc[:,:0],h[:,:0])):
            X=np.c_[A,M(mc,n)];Xt=np.c_[B,M(mv,n)]
            R.append(od(an.ridge(X,yc)(Xt)) if X.shape[1] else .5)
    # can last move be read (linear, 6-way argmax) from h / from scores
    for A,B in ((hc,h),(c(hc@V),c(h@V))):
        S=np.stack([an.ridge(A,O[mc[:,-1]][:,k])(B) for k in range(6)],1);R.append((S.argmax(1)==mv[:,-1]).mean())
    return R
if __name__=='__main__':
    for w,ss in (('arithmetic',range(1000,1040)),('scrambled',range(1000,1020))):
        with Pool(2) as p:R=np.array(p.map(f,[(w,s) for s in ss]))
        r=np.random.default_rng(0).integers(len(R),size=(10000,len(R)));print(w)
        for n in (0,1,2):
            d=R[:,3*n]-R[:,3*n+1];print(f' last {n} moves given: h {R[:,3*n].mean():.4f} scores {R[:,3*n+1].mean():.4f} moves only {R[:,3*n+2].mean():.4f} gap {d.mean():+.4f}',np.percentile(d[r].mean(1),[2.5,97.5]).round(4),(d>0).sum())
        print(' last move decodable from h, scores',R[:,9:].mean(0).round(3))
