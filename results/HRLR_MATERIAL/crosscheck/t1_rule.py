# T1 with its final rule, three rivals (nothing, random, false relative) and the near relative as control.
# The model of the solver (functions pair_dis, cells, rho_for) is the reviewer's, copied from review_tests/power.py; the rule below is new.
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
print("pass: far - rival, interval above 0 for all three | stop: not passed, near - random above 0, far - toughest rival ends below 5 points | else undecided")
print("rivals solve 45%, near relative truly gains 7 points,",S,"draws")
for n,dis in [(100,.3),(235,.3),(390,.5),(940,.3),(1560,.5)]:
    for lead in (0,.05,.07,.10):
        ps=[base+lead]+[base]*3+[base+.07]; pats,pr=cells(ps,rho_for(base,base+max(lead,.0),dis)); N=rng.multinomial(n,pr,size=S)/n
        def diff(i,j):
            d=pats[:,i]-pats[:,j]; m=N@d; return m,1.96*np.sqrt((N@(d*d)-m*m)/n)
        D=[diff(0,k) for k in(1,2,3)]; nm,nh=diff(4,2)
        ok=np.array([m-h>0 for m,h in D]).all(0); low=np.array([m+h for m,h in D]).min(0)<.05; near=nm-nh>0
        stop=~ok&near&low
        print(f"{n:5d} problems, {dis:.0%} disagree, true lead {100*lead:3.0f}: pass {ok.mean():.2f} | stop {stop.mean():.2f} | undecided {(~ok&~stop).mean():.2f} | near relative seen to help {near.mean():.2f} | stop, once it is seen {stop.sum()/near.sum():.2f}")
