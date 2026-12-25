# Chance that T1 passes as a whole. One hidden difficulty per problem + own luck per arm (probit, one factor).
# Cell probabilities by quadrature, then multinomial draws. No model, no training.
import numpy as np, itertools
from scipy.stats import norm
from scipy.optimize import brentq
rng=np.random.default_rng(20261225)
xs,ws=np.polynomial.hermite_e.hermegauss(80); ws=ws/ws.sum()
def pair_dis(p,q,r):
    a=norm.cdf((norm.ppf(p)+np.sqrt(r)*xs)/np.sqrt(1-r)); b=norm.cdf((norm.ppf(q)+np.sqrt(r)*xs)/np.sqrt(1-r))
    return ws@(a*(1-b)+b*(1-a))
def cells(ps,r):
    c=np.array([norm.cdf((norm.ppf(p)+np.sqrt(r)*xs)/np.sqrt(1-r)) for p in ps])
    pats=np.array(list(itertools.product([0,1],repeat=len(ps))))
    pr=np.array([ws@np.prod(np.where(pt[:,None]==1,c,1-c),axis=0) for pt in pats])
    return pats,pr/pr.sum()
def rho_for(p,q,dis):
    if pair_dis(p,q,0)<=dis: return 0.0
    return brentq(lambda r:pair_dis(p,q,r)-dis,0,.999)
base=.45; S=20000
print("base rate of the rivals",base,"; draws",S,"; 95% interval = 1.96 standard errors of the paired difference")
print("problems dis lead | one arm: table rule | 4 arms: interval>0 | 4 arms as written (lead>=5 AND interval>0) | same, near also beats nothing | 3 arms as written | half-width")
for n,dis in [(235,.3),(390,.5),(940,.3),(1560,.5),(100000,.3)]:
    for lead in (0,.05,.07,.10):
        r=rho_for(base,base+lead,dis)
        ps=[base+lead]+[base]*4+[base+.07]            # far+dict, 4 rivals, near relative (true gain 7)
        pats,pr=cells(ps,r)
        N=rng.multinomial(n,pr,size=S)/n
        def diff(i,j):
            d=pats[:,i]-pats[:,j]; m=N@d; v=N@(d*d)-m*m
            return m,1.96*np.sqrt(v/n)
        D=[diff(0,k) for k in range(1,5)]
        sig=np.array([m-h>0 for m,h in D]); big=np.array([m>=.05-1e-12 for m,h in D])
        nm,nh=diff(5,1)
        aw=(sig&big)
        print(f"{n:6d} {dis:.0%} {100*lead:4.0f} | {sig[0].mean():.3f} | {sig.all(0).mean():.3f} | {aw.all(0).mean():.3f} | {(aw.all(0)&(nm-nh>0)).mean():.3f} | {aw[:3].all(0).mean():.3f} | {100*D[0][1].mean():.1f}")
print("\nStop side: how often can a gain of 5 be ruled out (upper end of the interval below 5)?")
print("problems dis true lead | against one arm | against at least one of four (enough to stop: far is not 5 better than the toughest)")
for n,dis in [(235,.3),(390,.5),(940,.3),(1560,.5)]:
    for lead in (0,.02,.05):
        r=rho_for(base,base+lead,dis); pats,pr=cells([base+lead]+[base]*4,r); N=rng.multinomial(n,pr,size=S)/n
        out=[]
        for k in range(1,5):
            d=pats[:,0]-pats[:,k]; m=N@d; v=N@(d*d)-m*m; out.append(m+1.96*np.sqrt(v/n)<.05)
        out=np.array(out); print(f"{n:6d} {dis:.0%} {100*lead:3.0f} | {out[0].mean():.3f} | {out.any(0).mean():.3f}")
