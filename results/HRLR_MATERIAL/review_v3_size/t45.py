import numpy as np
from math import sqrt,comb
from scipy.stats import norm,t,binom
rng=np.random.default_rng(37)
z=lambda *s:rng.standard_normal(s,dtype=np.float32)
print('T4. Read as rates with margins (mine): "follows"/"changes as predicted" = more often than under the same swap with a random third address, interval above 0;')
print('    "stays still" = changes at most 5 points more often than running the same thing twice (interval ends below 5). Noise floor q = share that changes when nothing is swapped. Rates differ by 10 between kinds, by 5 between 5 starts (for stays still: by 3 and 1); same pairs of problems in every start.')
def rate(K,m,q,ex,margin,above,sk=.10,ss=.05,R=5,S=1500):
    d=np.zeros((S,R,K))
    ke=z(S,1,K)*sk; st=z(S,R,1)*ss; it=z(S,1,K,m)*sqrt(.5)
    p1=np.clip(q+ex+(ke+st)*(ex>0 or not above),.005,.995); p0=np.full((S,R,K),q)
    y=(it+z(S,R,K,m)*sqrt(.5)<norm.ppf(p1)[...,None]).mean(3)-(it+z(S,R,K,m)*sqrt(.5)<norm.ppf(p0)[...,None]).mean(3)
    a=y.mean(1);b=y.mean(2);M=y.mean((1,2)); A=R*a.var(1,ddof=1);B=K*b.var(1,ddof=1);E=((y-a[:,None]-b[:,:,None]+M[:,None,None])**2).sum((1,2))/((K-1)*(R-1))
    v=np.maximum(A+B-E,np.maximum(A,B)); df=v**2/(A**2/(K-1)+B**2/(R-1)+E**2/((K-1)*(R-1))); h=t.ppf(.975,df)*np.sqrt(v/(K*R))
    return ((M-h>0) if above else (M+h<margin)).mean()
for K,m in((20,4),(40,4),(60,4),(60,8),(120,4),(120,8)):
    print(f'    {K} kinds x {m} pairs: follows when true excess is 20: %.2f, 10: %.2f, 0: %.2f | stays still when nothing moves, floor .05: %.2f, floor .15: %.2f, floor .30: %.2f | called still although it moves by 10 (floor .15): %.2f'%(rate(K,m,.15,.20,0,True),rate(K,m,.15,.10,0,True),rate(K,m,.15,0,0,True),rate(K,m,.05,0,.05,False,0.03,.01),rate(K,m,.15,0,.05,False,.03,.01),rate(K,m,.30,0,.05,False,.03,.01),rate(K,m,.15,.10,.05,False,.05,.02)),flush=True)
print('T5 first part, picking. A share J of the problems truly needs both: both .60 solved, one piece .10, nothing .05; the rest are solved at one own rate whatever is handed over (Beta .5,.7). Pick: 5 runs, both right >=3, each single piece never right.')
N=400000; j=rng.random(N); u=rng.beta(.5,.7,N)
for J in(0,.02,.05,.10,.20):
    n=j<J; pb=np.where(n,.60,u);ps=np.where(n,.10,u);p0=np.where(n,.05,u)
    pick=(rng.binomial(5,pb)>=3)&(rng.binomial(5,ps)==0)&(rng.binomial(5,ps)==0); k=pick.mean()
    two=lambda p:1-(1-p)**2
    B,O,W=two(pb[pick]),1-(1-ps[pick])**2,two(p0[pick])
    print(f'    J {J:.2f}: picked {100*k:4.1f}%, truly needing both among them {n[pick].mean():.2f}; fresh runs: both two tries {B.mean():.2f}, one try each {O.mean():.2f}, nothing two tries {W.mean():.2f}, lead {100*(B.mean()-O.mean()):.0f}; screened for 320 picked: {320/k:,.0f} ({320/k*15:,.0f} answers), for 960 picked: {960/k:,.0f} ({960/k*15:,.0f} answers); joining lifts ALL problems by {100*J*(two(.6)-(1-.9**2)):.1f} points')
print('T5 first part, gate after picking, three rivals, spread 15 between kinds, dis .40:')
def g(K,m,L,S=20000,sk=.15,dis=.40):
    v=(sk*sk/2+dis/2/m)/K; X=rng.standard_normal((S,4))*sqrt(v); X[:,0]+=L; h=t.ppf(.975,K-1)*sqrt(2*v); d=X[:,[0]]-X[:,1:]; p=(d>h).all(1); return p.mean(),(~p&((d+h).min(1)<.05)).mean()
for K,m in((20,4),(40,4),(40,8),(80,8),(120,8),(160,8)): print(f'    {K} x {m}: pass at lead 10 %.2f, 20 %.2f, 40 %.2f | useless stopped %.2f'%(g(K,m,.10)[0],g(K,m,.20)[0],g(K,m,.40)[0],g(K,m,0)[1]))
print('T5 second part. Both pieces must be found: product of two finding rates (independent). Joined pair worth 40 points once found. Rivals: best ordinary address, always-the-most-common; pass = finds both more often AND solves more often, against both rivals')
def h(K,m,a,b,w=.40,S=20000):
    L1=a*a-b*b; d1=a*a*(1-b*b)+b*b*(1-a*a); L2=w*L1; d2=.28*d1+.0+.0; ok=np.ones(S,bool)
    for L,d,sk in((L1,d1,.10),(L2,max(d2,.05),.10*w)):
        v=(sk*sk/2+d/2/m)/K; X=rng.standard_normal((S,3))*sqrt(v); X[:,0]+=L; ok&=((X[:,[0]]-X[:,1:])>t.ppf(.975,K-1)*sqrt(2*v)).all(1)
    return L1,L2,ok.mean()
for a,b in((.35,.25),(.50,.35),(.70,.50)):
    print(f'    each piece found {a:.2f} against {b:.2f}: '+' ; '.join(f'{K} x {m}: %.2f'%h(K,m,a,b)[2] for K,m in((40,8),(120,8),(240,8),(480,8)))+'  (lead in finding both %.0f, in solving %.1f points)'%tuple(100*x for x in h(40,8,a,b)[:2]))
