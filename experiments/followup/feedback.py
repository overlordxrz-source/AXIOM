"""Own check of the follow-up's 'loses under 1.218 solves for ever' (two worlds, only right/wrong seen). python experiments/followup/feedback.py"""
from fractions import Fraction as F
import numpy as np
W0=(F(2,5),F(1,10),F(1,4)); W1=(F(2,5),F(3,5),F(0))
def policy(T):                                      # exact; state = (live mass world 0, live mass world 1) kept per (b hits, b misses, c misses), each world's loss booked apart
    live={(0,0,0):(F(1,2),F(1,2))}; l0=l1=F(0); out={}
    for t in range(1,T+1):
        new={}
        def add(k,x,y): a,b=new.get(k,(F(0),F(0))); new[k]=(a+x,b+y)
        for (i,j,k),(x,y) in live.items():
            if 3*y>=x: l0+=x*(W0[0]-W0[1]); add((i+1,j,k),x*W0[1],y*W1[1]); add((i,j+1,k),x*(1-W0[1]),y*(1-W1[1]))
            else: l0+=x*(W0[0]-W0[2]); l1+=y*W1[1]; add((i,j,k+1),x*(1-W0[2]),y)
        live=new; out[t]=(l0,l1,sum(x for x,_ in live.values()),sum(y for _,y in live.values()),sum(float(x*y)**.5 for x,y in live.values()))
    return out
R=policy(120); l0,l1,x,y,A=R[120]
# tail: future c-tries cost world 0 at most 4 expected tries * .15 of the mass still live; b-tries in world 0 and c-tries in world 1 together at most .6*sqrt(3)/sqrt(3)... = .30*sqrt3 or .60/sqrt3 per sqrt(xy)
import math
rho=max(math.sqrt(.06)+math.sqrt(.36),math.sqrt(.75)); coef=max(.3*math.sqrt(3),.6/math.sqrt(3)); tail=.6*float(x)+coef*A/(1-rho)
print(f'exact loss after 120 problems {float(l0+l1):.8f} (world 0: {2*float(l0):.4f}, world 1: {2*float(l1):.4f}, each on its own) | my tail bound {tail:.2e} | total below 1.218: {float(l0+l1)+tail<1.218}')
print('after 2, 4, 8, 40:',[round(float(R[t][0]+R[t][1]),5) for t in (2,4,8,40)])
def best(T,w1c=0.):                                 # best possible loss at horizon T, by backward induction over counts of (b hit, b miss, c hit, c miss); c hit certifies only if w1c = 0
    a0,a1=np.array([.4,.1,.25]),np.array([.4,.6,w1c]); lam=[]; 
    # belief grid on log odds is avoided for w1c=0: counts are exact
    n=T+1; i,j,k=np.ogrid[:n,:n,:n]; L=np.log(6.)*i+np.log(4/9)*j+np.log(1/.75)*k; w=1/(1+np.exp(-L)); V=np.zeros((n+1,)*3); 
    for t in range(1,T+1):
        m=T-t+1; ww=w[:m,:m,:m]; base=(1-ww)*.4+ww*.6
        hb=(1-ww)*.1+ww*.6; hc=(1-ww)*.25; qa=base-.4+V[:m,:m,:m]; qb=base-hb+hb*V[1:m+1,:m,:m]+(1-hb)*V[:m,1:m+1,:m]; qc=base-hc+(1-hc)*V[:m,:m,1:m+1]
        N=np.minimum(np.minimum(qa,qb),qc); V=np.zeros((m+1,)*3); V[:m,:m,:m]=N
    return V[0,0,0]
for T in (2,4,8,24,60,120): print('best possible loss at',T,'problems:',round(float(best(T)),5))
def grid(T,w1c,m=4001,lim=40.):                     # any w1c, belief on a fine grid of log odds, linear interpolation (numeric)
    s=np.linspace(-lim,lim,m); w=1/(1+np.exp(-s)); V=np.zeros(m); out={}; base=(1-w)*.4+w*.6; P=[(.4,.4),(.1,.6),(.25,w1c)]
    for t in range(1,T+1):
        q=[]
        for p,r in P:
            h=(1-w)*p+w*r; up=np.interp(s+(np.log(r/p) if r>0 else -2*lim),s,V); dn=np.interp(s+np.log((1-r)/(1-p)),s,V)
            if r==0: up=0*up
            q.append(base-h+h*up+(1-h)*dn)
        V=np.minimum.reduce(q)
        if t in (120,1000,4000,16000): out[t]=round(float(np.interp(0,s,V)),4)
    return out
print('numeric, best possible loss, impossible answer kept   :',grid(16000,0.)); print('numeric, best possible loss, made merely rare (1 in 100):',grid(16000,.01))
g=np.random.default_rng(5); n=20000; z=g.integers(0,2,n); lw=np.zeros(n); cert=np.zeros(n,bool); loss=np.zeros(n)      # simulated lives of the policy
for t in range(4000):
    b=(lw>=-np.log(3))&~cert; c=(lw<-np.log(3))&~cert; p=np.where(cert,.4,np.where(b,np.where(z,.6,.1),np.where(z,0,.25))); h=g.random(n)<p; loss+=np.where(z,.6,.4)-p
    lw+=np.where(b,np.where(h,np.log(6),np.log(4/9)),np.where(c&~h,np.log(1/.75),0)); cert|=c&h
print(f'simulated, 20,000 lives of 4,000 problems: loss {loss.mean():.3f} +- {loss.std()/n**.5:.3f}; worst life {loss.max():.1f}')
b=float(best(120)); print(f'at 120 problems: this policy {float(l0+l1):.10f}, best possible {b:.10f}, difference {float(l0+l1)-b:.1e}')
G={r:grid(64000 if False else 16000,r) for r in (.001,.01,.05)}; print('numeric, impossible answer made rare, best possible loss at 1,000 / 4,000 / 16,000 problems:',{r:[v[1000],v[4000],v[16000]] for r,v in G.items()}); print('same on a grid twice as fine, 1 in 100:',grid(4000,.01,8001))
