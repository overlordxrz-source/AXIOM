import an,numpy as np
from multiprocessing import Pool
def f(a):
    w,s=a;z=np.load(an.W0/f'{w}_{s}.npz');T=z['T'];E,U,W,V=[z[n][-1] for n in 'EUWV']
    def go(tag):
        st,mv=an.paths(T,6,s,tag);h=E[st[:,0]]
        for o in mv.T:h=np.tanh(h@W+U[o])
        return h,st[:,-1],mv[:,-1]
    h,y,m=go(1);hc,yc,mc=go(2);yc=yc*1.;g=(h@V).argmax(1);I,J=[],[]
    for q in range(21):
        ids=np.flatnonzero((g!=y)&(g==q));i,j=np.triu_indices(len(ids),1);I.append(ids[i]);J.append(ids[j])
    I=np.concatenate(I);J=np.concatenate(J);t=y[I]!=y[J];I,J=I[t],J[t];od=lambda v:.5+.5*(np.sign(v[I]-v[J])*np.sign(y[I]-y[J])).mean()
    Q=np.linalg.svd(V,full_matrices=False)[0];n=lambda H:H-(H@Q)@Q.T;c=lambda l:l-l.mean(1,keepdims=True);O=np.eye(6)
    fit=lambda A,B:od(an.ridge(A,yc)(B))
    return [fit(hc,h),fit(hc@V,h@V),fit(c(hc@V),c(h@V)),fit(n(hc),n(h)),fit(O[mc],O[m])]
if __name__=='__main__':
    for w,ss in (('arithmetic',range(1000,1040)),('scrambled',range(1000,1020))):
        with Pool(2) as p:R=np.array(p.map(f,[(w,s) for s in ss]))
        r=np.random.default_rng(0).integers(len(R),size=(10000,len(R)));ci=lambda v:(v.mean().round(4),np.percentile(v[r].mean(1),[2.5,97.5]).round(4).tolist(),int((v>0).sum()))
        print(w,'h, raw scores, centred, 27 dims blind to raw scores, last move',R.mean(0).round(4));print(' h-raw',ci(R[:,0]-R[:,1]),'raw-centred',ci(R[:,1]-R[:,2]),'blind27',ci(R[:,3]))
