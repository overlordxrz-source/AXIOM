import an,numpy as np,experiment as X
from multiprocessing import Pool
def krr(A,y,B):
    mu,sd=A.mean(0),np.sqrt(A.var(0).mean()); A=(A-mu)/sd;B=(B-mu)/sd; d=lambda P,Q:((P**2).sum(1)[:,None]+(Q**2).sum(1)-2*P@Q.T)
    DA=d(A,A);DB=d(B,A);m=np.median(DA);best=None;n=len(y);ym=y.mean()
    for g in (.1,.3,1,3):
        w,Q=np.linalg.eigh(np.exp(-g*DA/m)); q=Q.T@(y-ym)
        for lam in 10.**np.arange(-5,2):
            c=Q@(q/(w+lam)); inv=((Q**2)/(w+lam)).sum(1); e=((c/inv)**2).mean()
            if best is None or e<best[0]: best=(e,g,c)
    return np.exp(-best[1]*DB/m)@best[2]+ym
def f(s):
    z=np.load(an.W0/f'arithmetic_{s}.npz');T=z['T'];E,U,W,V=[z[n][-1] for n in 'EUWV']
    def go(tag):
        st,mv=an.paths(T,6,s,tag);h=E[st[:,0]]
        for o in mv.T:h=np.tanh(h@W+U[o])
        return h,st[:,-1]
    h,y=go(1);hc,yc=go(2);c=lambda l:l-l.mean(1,keepdims=True);l=h@V;g=l.argmax(1);bad=g!=y
    I,J=[],[]
    for q in range(21):
        ids=np.flatnonzero(bad&(g==q));i,j=np.triu_indices(len(ids),1);I.append(ids[i]);J.append(ids[j])
    I=np.concatenate(I);J=np.concatenate(J);t=y[I]!=y[J];I,J=I[t],J[t]
    od=lambda v:.5+.5*(np.sign(v[I]-v[J])*np.sign(y[I]-y[J])).mean()
    sub=slice(None,None,1);perm=np.random.default_rng(s).permutation(2100)[:1500];hc,yc=hc[perm],yc[perm].astype(float);lc=c(hc@V);lt=c(l)
    ps=np.c_[an.sm(lc),np.tanh(lc/10)];pt=np.c_[an.sm(lt),np.tanh(lt/10)]
    return [od(krr(hc,yc,h)),od(krr(lc,yc,lt)),od(krr(ps,yc,pt)),od(an.ridge(hc,yc)(h)),od(an.ridge(lc,yc)(lt)),od(krr(hc,np.random.default_rng(1).permutation(yc),h))]
if __name__=='__main__':
    with Pool(2) as p:R=np.array(p.map(f,range(1000,1020)))
    print('krr_h krr_logits krr_probs ridge_h ridge_logits CTRL_shuffled\n',R.mean(0).round(4)); r=np.random.default_rng(0).integers(20,size=(10000,20))
    for a,b in ((0,1),(0,2),(3,4)): d=R[:,a]-R[:,b];print(a,b,d.mean().round(4),np.percentile(d[r].mean(1),[2.5,97.5]).round(4),(d>0).sum(),'/20')
