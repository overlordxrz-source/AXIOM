# Which size reaches 8 in 10? Per-kind means and covariance of the 7 arms from 60,000 simulated kinds (model of t1.py), then the arm means of a run with K kinds
# are drawn as a normal vector with covariance/K. Checked against t1.py at 120 x 8.
import numpy as np
from math import sqrt
from scipy.stats import norm,t
rng=np.random.default_rng(32)
def kinds(m,lead,sd,mode,N=60000,rho=.63,near=.07,tries=1,only=None):
    z=lambda *s:rng.standard_normal(s,dtype=np.float32)
    G=z(N); mk=lambda r:sd*(sqrt(r)*G+sqrt(1-r)*z(N))
    if mode=='same': base=0; pk=fa=di=sd*G; ra=fl=ne=0*G
    else: base=.15*z(N); pk,fa,di=mk(.7),mk(.7),mk(.7); ra,fl,ne=.5*sd*z(N),.5*sd*z(N),sd*z(N)
    P=[lead+pk,0*G,ra,fl,near+ne,lead+fa,lead+di]; d=z(N,m)*sqrt(rho); Y=[]
    for p in P:
        thr=norm.ppf(np.clip(.45+base+p,.01,.99)).astype(np.float32)[:,None]
        if tries==1: Y.append((d+z(N,m)*sqrt(1-rho)<thr).mean(1))
        else:
            it=z(N,m)*sqrt((1-rho)/2); Y.append(sum((d+it+z(N,m)*sqrt((1-rho)/2)<thr).mean(1) for _ in range(tries))/tries)
    Y=np.array(Y,dtype=float); return Y.mean(1),np.cov(Y)
def run(mu,C,K,S=20000):
    Y=rng.multivariate_normal(mu,C/K,S).T; c=t.ppf(.975,K-1)
    h=lambda a,b:c*sqrt((C[a,a]+C[b,b]-2*C[a,b])/K)
    ps=np.all([Y[0]-Y[j]-h(0,j)>0 for j in(1,2,3)],0); best=Y[1:4].argmax(0)+1; ar=np.arange(S)
    low=lambda a:Y[a]-Y[best,ar]+np.array([0]+[h(a,j) for j in(1,2,3)])[best]<.05
    return ps.mean(),(~ps&(Y[4]-Y[2]-h(4,2)>0)&low(0)&low(5)&low(6)).mean()
Ks=[20,30,40,50,60,80,100,120,140,160,180,200,220,240,260,280,300,350,400,450,500,600,800]
def need(mu,C,i): return next((K for K in Ks if run(mu,C,K)[i]>=.80),None)
print('check at 120 kinds x 8, spread 10:',{(mode,l):tuple(round(float(v),2) for v in run(*kinds(8,l,.10,mode),120)) for mode in('same','wider') for l in(0,.05,.07,.10)})
print('fewest kinds (problems in brackets) for 8 in 10; tries = answers drawn per problem and arm')
f=lambda K,m:'over 800' if K is None else f'{K} ({K*m})'
for mode in('same','wider'):
    for sd in(.05,.10,.20):
        for m,tr in((4,1),(8,1),(16,1),(8,4)):
            p=[need(*kinds(m,l,sd,mode,tries=tr),0) for l in(.05,.07,.10)]; s=need(*kinds(m,0,sd,mode,tries=tr),1)
            print(f'{mode:5s} spread {100*sd:2.0f}, {m:2d} per kind, {tr} tries: pass at lead 5: {f(p[0],m)} | 7: {f(p[1],m)} | 10: {f(p[2],m)} || useless stopped: {f(s,m)}',flush=True)
