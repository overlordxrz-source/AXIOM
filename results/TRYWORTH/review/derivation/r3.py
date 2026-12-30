import numpy as np, math
from math import log, exp, sqrt
rng=np.random.default_rng(9)
H=lambda a:(1-2*a)*log((1-a)/a)
print('C2. equal gaps, stop when the summed odds of the other ways <= a/(1-a), done in logs')
def rounds(k,a,n=8000,sig=2.,g=1.):
    S=np.zeros((n,k)); mu=np.r_[0,-g*np.ones(k-1)]; cnt=0; c2=np.zeros(n); idx=np.arange(n); t=0
    while len(S):
        cnt+=len(S); t+=1; S=S+mu+rng.normal(0,sig,S.shape); z=g*S/sig**2; o=np.sort(z,1); m=o[:,-1:]; r=np.log(np.exp(o[:,:-1]-o[:,-2:-1]).sum(1))+o[:,-2]-m[:,0]
        d=r<=log(a)-math.log1p(-a); c2[idx[d]]=t; S=S[~d]; idx=idx[~d]
    return c2.mean(), c2.std()/sqrt(n)
for a in (.1,1e-2,1e-4,1e-8,1e-16,1e-32,1e-64):
    x,y=rounds(11,a),rounds(4,a); print(f'  a={a:g}: 11 ways {x[0]:.2f}+-{x[1]:.2f}, 4 ways {y[0]:.2f}+-{y[1]:.2f}, saved {x[0]-y[0]:.2f} rounds, share of rounds {1-y[0]/x[0]:.3f}, share of single tests {1-4*y[0]/(11*x[0]):.3f}')
print('  separate doubts, one error a for the whole answer (a/m each, no overshoot): share',{a:round(1-4*H(a/4)/(11*H(a/11)),4) for a in (.1,.01,1e-4,1e-8,1e-16)},'7/11 =',round(7/11,4))
print('B2. fixed number of tries, odd n only, log-linear between odd n (control: relation = 1 try must save 1)')
def err(n,p,j):
    r=p/(1-p); q=r**j/(1+r**j); e=0
    for i in range(n+1):
        c=math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1); x=exp(c+i*log(p)+(n-i)*log(1-p)); y=exp(c+i*log(1-p)+(n-i)*log(p))
        e+=.5*(min(x*q,y*(1-q))+min(x*(1-q),y*q))
    return e
for p in (.6,.9):
    for j in (1,2,3,5):
        r=p/(1-p); q=r**j/(1+r**j); o=[]
        for n in ((20,100,400) if p==.6 else (10,40,100)):
            t=log(err(n,p,j)); m=1
            while log(err(m+2,p,0))>t+1e-9: m+=2
            a,b=log(err(m,p,0)),log(err(m+2,p,0)); o.append(round(m+2*(a-t)/(a-b)-n,2))
        print(f'   p {p}, relation={j} agreeing tries: J/D {j*(2*q-1)/(2*p-1):.3f}, ratio of -ln Bhattacharyya {log(4*q*(1-q))/log(4*p*(1-p)):.3f}, measured {o}')
print('B3. unequal tries, exact forward sums')
PA,PB,RA,RB=(.2,.8),(.01,.99),(.9,.1),(.5,.5); U=log(20); d=log(.8/.99)
def fw(P,l,A,T=6000):
    if abs(l)>=A: return 0.
    w=np.zeros(T+2); w[0]=1; E=0
    for n in range(T):
        i=np.arange(n+1); L=l+i*U+(n-i)*d; live=np.abs(L)<A; v=w[:n+1]*live; s=v.sum(); E+=s
        if s<1e-13: break
        w=np.zeros(T+2); w[:n+1]+=v*P[1]; w[1:n+2]+=v*P[0]
    return E
kl=lambda P,Q:sum(a*log(a/b) for a,b in zip(P,Q)); DA,DB,JA,JB=kl(PA,PB),kl(PB,PA),kl(RA,RB),kl(RB,RA)
print(f'   pooled {(JA+JB)/(DA+DB):.3f}, mean of ratios {(JA/DA+JB/DB)/2:.3f}')
for a in (1e-2,1e-3,1e-4,1e-6,1e-8,1e-12,1e-20):
    A=log((1-a)/a) if a>1e-15 else -log(a); s=[fw(P,0.,A)-sum(R[i]*fw(P,log(RA[i]/RB[i]),A) for i in (0,1)) for P,R in ((PA,RA),(PB,RB))]; print(f'   a={a:g}: saved A {s[0]:.3f} B {s[1]:.3f} mean {sum(s)/2:.3f}')
