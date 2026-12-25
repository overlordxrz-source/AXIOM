import numpy as np
from math import sqrt
from scipy.stats import norm,t
from t3c import go,T
rng=np.random.default_rng(40)
print('=== REPAIR')
def fixed(L,K,m,sf,F,ss=.03,sk=.10,dis=.30,R=5,S=40000,riv=5,sample=False):
    # fields drawn anew each time (difference varies by sf between them); interval over kinds and starts only (sample=False) or also over fields (sample=True)
    tr=np.array([1,1,1,0,0,0]); vk=sk*sk/2/K+dis/2/(K*m); n=R*F
    X=rng.standard_normal((S,6))*sf/sqrt(2*F)+rng.standard_normal((S,6))*sqrt(vk)+tr*rng.standard_normal((S,6))*ss/sqrt(n); X[:,0]+=L
    ok=np.ones(S,bool); one=None
    for j in range(1,riv+1):
        v=2*vk+(1+tr[j])*ss*ss/n; h=norm.ppf(.975)*sqrt(v)*1.01; ok&=X[:,0]-X[:,j]>h; one=ok.copy() if one is None else one
    return one.mean(),ok.mean()
print('interval over kinds and starts only, but fields really are a sample; no lead on average over ALL fields: passes one rival / all five')
for sf in(0,.05,.10):
    for F in(8,12): print(f'   fields vary {100*sf:2.0f}, {F} fields: 120 x 8 %.3f / %.3f ; 200 x 8 %.3f / %.3f'%(fixed(0,120,8,sf,F)+fixed(0,200,8,sf,F)))
print('odds for T3 finding with the repaired rule (lead averaged over the 8 fields), 5 starts:')
G=np.arange(-.30,.40,.01)
for ss in(.03,.15):
    for K in(120,200):
        pw=np.array([go([g,0,0,0,0,0,g+.15],T,K,8,ss,.10,.30,5,8,True)[0] if g>0 else 0 for g in G]); o=[]
        for mean in(-.05,0,.05): w=norm.pdf(G,mean,.10); w/=w.sum(); o.append((w*pw).sum())
        print(f'   starts vary {100*ss:2.0f}, {K} x 8: belief -5 +- 10: {o[0]:.2f}; 0 +- 10: {o[1]:.2f}; +5 +- 10: {o[2]:.2f}')
from t3 import scores,iv
o={}
G2=np.arange(-.30,.40,.01)
for F in(8,24):
    pw=[]
    for g in G2:
        if g<=0: pw.append(0);continue
        X=scores([g,0,0,0,0,0],[1,1,1,0,0,0],F,.10,.03,.10,.30,'turn',S=1500,K=200); pw.append(np.array([iv(X[:,0]-X[:,j],'fields')[0]>0 for j in range(1,6)]).all(0).mean())
    pw=np.array(pw); w=norm.pdf(G2,-.05,.10); w/=w.sum(); print(f'   interval over fields as a sample, {F} fields, 200 x 8, starts 3, belief -5 +- 10: {(w*pw).sum():.2f}')
