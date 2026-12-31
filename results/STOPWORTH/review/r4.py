"""k=2 wavering: many prices inside each tenfold; limit shares of size relations; k=1/2 closed-form correction; saving split into tries / loss and by d"""
import numpy as np, time
from multiprocessing import Pool
from scipy.special import gamma
from scipy.integrate import quad
import dp
def job(a):
    k,c=a
    if k is None: return dp.solve(c,dp.one,dp.flat)/c
    return 2*dp.solve(c,dp.lead(k,.8),dp.flat)/c
def split(a):
    name,c=a; x,w=np.polynomial.legendre.leggauss(16); E=np.array([1e-3,.004,.01,.02,.04,.08,.15,.25,.5,.75,1]); d=np.concatenate([(b-a)/2*x+(a+b)/2 for a,b in zip(E,E[1:])]); W=np.concatenate([(b-a)/2*w for a,b in zip(E,E[1:])])
    if name=='none': ps=[dp.one]; cu=()
    elif name[0]=='lead': ps=[dp.lead(name[1],.8),dp.lead(name[1],-.8)]; cu=()
    else: q=name[1]; ps=[lambda x:1-q+(2*q-1)*(np.abs(x)>.5),lambda x:q-(2*q-1)*(np.abs(x)>.5)]; cu=(.5,)
    T=0;L=0;V=0
    for p in ps:
        v,lo,hi=dp.solve(c,p,dp.flat,cu,keep=True); V+=v/c; t,m=dp.walk(lo,hi,d); t2,m2=dp.walk(lo,hi,-d)
        T=T+.5*(p(d)*t+p(-d)*t2); L=L+.5*(p(d)*d*m+p(-d)*d*(1-m2))/c
    return d,W,T,L,V
if __name__=='__main__':
    t0=time.time(); C=10**-(3+np.arange(0,21)/10); C2=np.r_[C[C>9.9e-6]]
    T=[(k,c) for c in C2[::-1] for k in (None,1,2)]
    with Pool(6) as P:
        R=dict(zip(T,P.map(job,T,1)))
        for k in (1,2):
            s=np.array([R[None,c]-R[k,c] for c in C2]); print(f'k={k}: ten prices per tenfold from 1e-3:',np.round(s,4)); print('   means of the two tenfolds:',s[:10].mean().round(4),s[10:20].mean().round(4),'swing',np.ptp(s[:10]).round(4),np.ptp(s[10:20]).round(4))
        N=['none',('lead',.5),('lead',.75),('lead',1),('lead',2),('size',.9),('size',1.)]; S=P.map(split,[(n,1e-5) for n in N],1)
    d,W,T0,L0,V0=S[0]; far=d>.5; mid=d>.25; print('policy walked forward, c=1e-5, bill',(W*(T0+L0)).sum(),'backward',V0,'tries',(W*T0).sum(),'loss',(W*L0).sum())
    for n,(d,W,T1,L1,V1) in zip(N[1:],S[1:]):
        dt,dl=W*(T0-T1),W*(L0-L1); a=dt.sum()+dl.sum(); print(n,f'saved {a:.4f} (backward {V0-V1:.4f}): tries {dt.sum():.4f}, loss {dl.sum():.4f}; part from |d|>.5: {(dt+dl)[far].sum()/a:.3f}; |d|>.25: {(dt+dl)[mid].sum()/a:.3f}')
    print('limit, part from |d|>.5 (half of the questions):'); 
    kl=lambda p,q:sum(x*np.log(x/y) for x,y in ((p,q),(1-p,1-q)) if x>0)
    for k in (.55,.6,.75,1,2):
        f=lambda a:kl((1+.8*a**k)/2,.5)/kl((1+a)/2,.5); a,b=quad(f,0,.5,limit=300)[0],quad(f,.5,1)[0]; print('  k',k,round(b/(a+b),3),round(a+b,3))
    # limit shares: bill = B c^-1/3 + b log(1/c) + e
    c=np.array([1e-5,1e-6,1e-7]); y=np.array([120.322,275.604,615.150]); B=np.linalg.solve(np.c_[c**(-1/3),-np.log(c),np.ones(3)],y)[0]
    Y=np.geomspace(1e-5,400,60001)
    def g(u): z=np.exp(np.linspace(np.log(1e-4),np.log(60),20001))/u; return min(u/2,(u/(1+np.exp(np.minimum(2*u*z,700)))+z*np.tanh(u*z)/u).min())
    X=quad(g,0,3,limit=300,epsabs=1e-7)[0]+quad(g,3,np.inf,limit=300,epsabs=1e-7)[0]
    print(f'bill constant {B:.4f} (fit), with |d| told exactly {X:.4f}: share in the limit {1-X/B:.4f}; |d|<c^1/3: about {.1702/B:.4f}')
    print('k=1/2: step per tenfold = (C^2/3) ln10 (1+Gamma(2.5)/sqrt(2 log 1/c))^2, leading correction:',{f'1e-{j}':round(.64/3*np.log(10)*(1+gamma(2.5)/np.sqrt(2*(j-.5)*np.log(10)))**2,3) for j in (5,6,7,12,18,50,200)})
    print(time.time()-t0)
