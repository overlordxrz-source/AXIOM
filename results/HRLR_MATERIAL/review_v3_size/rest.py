import numpy as np
from math import sqrt
from scipy.stats import norm,t
from t1_size import kinds
from t3 import scores,iv
rng=np.random.default_rng(38)
print('1. PILOT, about 100 problems. Can it show the spread between kinds? estimate = sqrt(variance between kind means - what chance alone gives), 0 if negative; 5th, 50th, 95th percentile')
for K,m in((20,5),(12,8),(50,2),(60,8),(120,8)):
    o=[]
    for sd in(0,.05,.10,.20):
        d=rng.normal(0,sd,(20000,K))+rng.normal(0,sqrt(.28/m),(20000,K)); e=np.sqrt(np.maximum(d.var(1,ddof=1)-.28/m,0)); o.append(f'true {100*sd:2.0f}: '+'/'.join('%.0f'%(100*x) for x in np.percentile(e,(5,50,95))))
    v=[]
    for L in(.07,.15):
        for sd in(0,.10,.20):
            x=L+rng.normal(0,sd,(20000,K))+rng.normal(0,sqrt((.28-L*L)/m),(20000,K)); v.append('%.2f'%(x.mean(1)>t.ppf(.975,K-1)*x.std(1,ddof=1)/sqrt(K)).mean())
    print(f'   {K} kinds x {m}: '+' ; '.join(o)+f' || gain 7 seen at spread 0/10/20: {"/".join(v[:3])}; gain 15: {"/".join(v[3:])}')
print('2. CEILING TEST: nothing, random, near relative, method in one sentence. Ends if neither beats the tougher of nothing and random and BOTH end below 5. Spread 10.')
def ceil(mu,C,K,S=20000):   # columns of kinds(): 1 nothing 2 random 4 near 0 = method sentence (same spread)
    Y=rng.multivariate_normal(mu,C/K,S).T; c=t.ppf(.975,K-1); h=lambda a,b:c*sqrt((C[a,a]+C[b,b]-2*C[a,b])/K); b=np.where(Y[1]>Y[2],1,2); ar=np.arange(S)
    H=lambda a:np.where(b==1,h(a,1),h(a,2)); d=lambda a:Y[a]-Y[b,ar]
    win=np.any([np.all([Y[a]-Y[j]-h(a,j)>0 for j in(1,2)],0) for a in(0,4)],0); return win.mean(),(~win&(d(0)+H(0)<.05)&(d(4)+H(4)<.05)).mean()
for K,m,tr in((60,8,1),(60,8,4),(80,8,4),(100,8,4),(120,8,1),(120,8,4),(160,8,1),(200,8,1)):
    r=[ceil(*kinds(m,L,.10,'wider',tries=tr,near=L),K) for L in(0,.05,.10)]
    print(f'   {K} kinds x {m}, {tr} tries, {4*K*m*tr} answers: ends when nothing helps %.2f ; ends although both help by 5 %.3f, by 10 %.3f ; seen to help at 5 %.2f, at 10 %.2f'%(r[0][1],r[1][1],r[2][1],r[1][0],r[2][0]))
print('3. ODDS = belief about the true lead over the toughest rival x computed chance')
from t1_size import run
G=np.arange(-.10,.25,.01)
def odds(mean,sd,pw): w=norm.pdf(G,mean,sd); w/=w.sum(); return (w*pw).sum()
for tr in(1,4):
    pw=np.array([run(*kinds(8,g,.10,'wider',N=20000,tries=tr),120,S=4000)[0] if g>0 else 0 for g in G]); print(f'   T1, 120 x 8, {tr} tries, belief 1 +- 4 (reviewer 3): {odds(.01,.04,pw):.2f}; 2 +- 4: {odds(.02,.04,pw):.2f}; 3 +- 5: {odds(.03,.05,pw):.2f}; truly ahead by more than 0 under 1 +- 4: {norm.sf(-.25):.2f}')
def p3(F,d,h,L): X=scores([L,0,0,0,0,0],[1,1,1,0,0,0],F,.10,.03,.10,.30,d,S=1500); return np.array([iv(X[:,0]-X[:,j],h)[0]>0 for j in range(1,6)]).all(0).mean()
for F in(8,12):
    pw=np.array([p3(F,'turn','fields',g) if g>0 else 0 for g in G]); print(f'   T3 finding, {F} fields, belief about A minus toughest of five -5 +- 10: {odds(-.05,.10,pw):.3f}; 0 +- 10: {odds(0,.10,pw):.3f}; +5 +- 10: {odds(.05,.10,pw):.3f}; (truly ahead: {norm.sf(.5):.2f}, .50, {norm.sf(-.5):.2f})')
print('4. FIELDS needed for 8 in 10, five rivals, finding, starts 3, 960 questions:')
for sf in(.05,.10):
    for d,h in(('turn','fields'),('split','both')):
        r=[]
        for L in(.05,.10,.15):
            k=None
            for F in(4,5,6,7,8,9,10,11,12,14,16,18,20,24,28,32,40):
                X=scores([L,0,0,0,0,0],[1,1,1,0,0,0],F,sf,.03,.10,.30,d,S=2500)
                if np.array([iv(X[:,0]-X[:,j],h)[0]>0 for j in range(1,6)]).all(0).mean()>=.8: k=F;break
            r.append(str(k) if k else 'over 40')
        print(f'   fields vary {100*sf:2.0f}, {d}: lead 5 {r[0]}, lead 10 {r[1]}, lead 15 {r[2]}')
