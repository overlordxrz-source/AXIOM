# T1 (third version of ASSESSMENT section 5), own program, written after reading the checker's t1.py but sharing no code.
# Unit of the interval = kind of build: mean difference per kind, t interval over kinds.
# Pass: package above 0 against nothing, random, false. Stop: not passed, near-random above 0, and package, far alone, dictionary alone
# each end below 5 against their toughest rival (= the best OBSERVED of nothing, random, false).
# mode 'same'  : checker's assumptions (rivals equal in every kind, near gains a fixed 7, three far forms share one kind effect)
# mode 'wider' : near gain varies between kinds as much as the far one; random and false vary by half of it; far forms correlated .7; kinds differ in difficulty (sd 15)
import sys,numpy as np
from math import sqrt
from scipy.stats import norm,t
rng=np.random.default_rng(31)
def sim(K,m,lead,sd,mode,S=2000,rho=.63,near=.07,tries=1,forms=None):
    z=lambda *s:rng.standard_normal(s,dtype=np.float32)
    G=z(S,K); mk=lambda r:sd*(sqrt(r)*G+sqrt(1-r)*z(S,K))
    if mode=='same': base=0; pk=fa=di=sd*G; ra=fl=0; ne=0
    else: base=.15*z(S,K); pk,fa,di=mk(.7),mk(.7),mk(.7); ra,fl=.5*sd*z(S,K),.5*sd*z(S,K); ne=sd*z(S,K)
    lf=lead if forms is None else forms
    P=[lead+pk,0*G,ra+0*G,fl+0*G,near+ne+0*G,lf+fa,lf+di]     # package, nothing, random, false, near, far alone, dictionary alone
    d=z(S,K,m)*sqrt(rho); Y=[]
    for p in P:
        thr=norm.ppf(np.clip(.45+base+p,.01,.99)).astype(np.float32)[...,None]
        if tries==1: y=(d+z(S,K,m)*sqrt(1-rho)<thr).mean(2)
        else:
            it=z(S,K,m)*sqrt((1-rho)/2); y=sum((d+it+z(S,K,m)*sqrt((1-rho)/2)<thr).mean(2) for _ in range(tries))/tries   # half of the noise belongs to problem x arm, half to the single try
        Y.append(y)
    c=t.ppf(.975,K-1)/sqrt(K)
    def iv(a,b): x=Y[a]-Y[b]; M=x.mean(1); h=c*x.std(1,ddof=1); return M-h,M+h
    lo=np.array([iv(0,j)[0] for j in(1,2,3)]); ps=(lo>0).all(0)
    best=np.array([Y[j].mean(1) for j in(1,2,3)]).argmax(0)
    low=lambda a:np.array([iv(a,j)[1] for j in(1,2,3)])[best,np.arange(S)]<.05
    nr=iv(4,2)[0]>0
    return ps.mean(),(~ps&nr&low(0)&low(5)&low(6)).mean(),nr.mean(),(lo[0]>0).mean()
if __name__=='__main__':
    a=rng.standard_normal(10**6)*sqrt(.63); y=[a+rng.standard_normal(10**6)*sqrt(.37)<norm.ppf(.45) for _ in'ab']; print('two equal arms disagree on %.2f of problems'%(y[0]!=y[1]).mean())
    print('columns: pass at lead 5 | 7 | 10 || useless one stopped | useless one passes || stop although lead is 5 | 10 || near relative seen')
    for mode in('same','wider'):
        for K,m in((20,47),(120,8)):
            for sd in(0,.05,.10,.20):
                r={l:sim(K,m,l,sd,mode) for l in(0,.05,.07,.10)}
                print(f'{mode:5s} {K:3d} kinds x {m:2d}, spread {100*sd:2.0f}: '+' | '.join('%.2f'%r[l][0] for l in(.05,.07,.10))+' || %.2f | %.3f || %.2f | %.2f || %.2f'%(r[0][1],r[0][0],r[.05][1],r[.10][1],r[0][2]),flush=True)
