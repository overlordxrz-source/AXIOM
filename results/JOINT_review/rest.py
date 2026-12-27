"""Reviewer: section 4 (the jump), BY_PARTS, and the sign of the 'loss at every size'. Own code."""
import numpy as np, math
g=np.random.default_rng(99)
print("I. THE JUMP  x = 1-(1-s)exp(-c x^2), smallest solution by bisection on the first sign change")
def low(c,s):
    x=np.linspace(s,1-1e-12,2000001); f=1-(1-s)*np.exp(-c*x*x)-x; k=np.flatnonzero(f<=0); return x[k[0]] if len(k) else 1.
def jump(s):   # tangent: x/(1-x) = 2 ln((1-s)/(1-x)), smaller root
    x=np.linspace(s+1e-9,.5,4000001); f=x/(1-x)-2*np.log((1-s)/(1-x)); k=np.flatnonzero((f[:-1]>0)&(f[1:]<=0)|(f[:-1]<0)&(f[1:]>=0)); xs=x[k[0]] if len(k) else None; return (xs,math.log((1-s)/(1-xs))/xs**2) if xs else None
for s in (.05,.1,.15,.17,.175,.176): 
    j=jump(s); print(f"   s {s}: jump at", "none" if j is None else f"c = {j[1]:.4f}, known before {j[0]:.4f}, after {low(j[1]*1.0002,s):.4f}")
print("   1-sqrt(e)/2 =",round(1-math.e**.5/2,5))
def world(n,c,s):
    a,b,z=g.integers(0,n,(3,int(c*n))); k=g.random(n)<s
    while True:
        o=k.sum(); k[z[k[a]&k[b]]]=True
        if k.sum()==o: return o/n
for c in (3,5,5.3,5.5): print(f"   c {c}: equation {low(c,.05):.4f}, 200,000 things by lot {np.mean([world(200000,c,.05) for _ in range(3)]):.4f}")
print("   worth of one more note, in things it makes known (dx/dc):")
for s,cs in ((.05,(1,3,5,5.3,5.4,5.42,5.5,7)),(.15,(1,1.8,2.1,2.18,2.2,2.3,2.5,3)),(.17,(1,1.9,2.02,2.04,2.1,2.3))):
    o=[]
    for c in cs: x=low(c,s); o.append(f"{c}: {(1-x)*x*x/(1-2*c*x*(1-x)):.3f}")
    print(f"     s {s}:","  ".join(o))
x=low(1,.05); print("   but a note whose two premises are known and whose conclusion is not: worth at least 1 in any shelf; share of such notes at c=1: %.4f"%(x*x*(1-x)))
print("II. BY PARTS")
def ex(K,m,a): n1=(1-1/K)**m; n2=(1-2/K)**m; return 1-n1,1+(K-1)*((1-2*n1+n2)*(1-a)+(n1-n2)+n2/2)
for K,m in ((20,100),(100,100),(100,400)): print("  ",K,m,round(ex(K,m,.5)[0],2),[round(ex(K,m,a)[1],1) for a in (.5,.69,.92,1)])
def play(K,m,a,n=30000):   # another score law with the same pairwise quality: true ~ U^(1/k), wrong ~ U, P(true>wrong)=k/(k+1)
    k=a/(1-a); on=np.zeros((n,K),bool); on[np.arange(n)[:,None],g.integers(0,K,(n,m))]=True; z=g.random((n,K)); z[:,0]=z[:,0]**(1/k); z=np.where(on,z,z-5); u=g.random((n,K))-5; z=np.where(on,z,u); return 1+(z[:,1:]>z[:,:1]).sum(1).mean()
print("   other score law, by lot:",[(K,m,a,round(play(K,m,a),1)) for K,m,a in ((20,100,.69),(100,400,.69),(100,400,.92),(100,100,.92))])
print("   uneven sorts (chance of sort i ~ 1/i, K 100), shelf by the same chances, NO finder: list by lot against 'sorts with most notes first'")
K=100; p=1/np.arange(1,K+1); p/=p.sum()
for m in (10,100,400):
    r=[]
    for _ in range(20000):
        y=g.choice(K,p=p); c=np.bincount(g.choice(K,m,p=p),minlength=K)+g.random(K)*.5; r.append(1+(c>c[y]).sum())
    print(f"     m {m}: list by lot 50.5, by number of notes {np.mean(r):.1f}   (knowing the chances: {(p*np.arange(1,K+1)).sum():.1f})")
print("III. T 300, e .1, look .1, join .01, N 1000: first pile read whole, second one note at a time, matches tried at once, stop when found")
N,T,l,j,e=1000,300,.1,.01,.1
for m in (70,93,115):
    h=(m/T)**2; n=60000; res=[]
    for there in (1,0):
        q=np.empty(n)
        for i in range(n):
            w=g.binomial(m,e,m); pos=g.integers(m) if there else -1
            if there: w[pos]=g.binomial(m-1,e)+1
            tot=w.sum(); a=g.integers(0,N,tot); end=np.cumsum(w)
            if there: a[(end[pos]-w[pos])+g.integers(w[pos])]=0
            hit=np.flatnonzero(a==0)
            if len(hit): s=hit[0]; looks=m+np.searchsorted(end,s,side="right")+1; q[i]=looks*l+j*(s+1)+(len(np.unique(a[:s]))+1 if there else 0)
            else: q[i]=2*m*l+j*tot
        res.append((q.mean(),q.std()/n**.5))
    # not there: y is independent of all names, so the checks are (N+1)/2 on average exactly
    print(f"   m {m}: gain {h*((N+1)/2-res[0][0])-(1-h)*res[1][0]:+.2f} +- {2*math.hypot(h*res[0][1],(1-h)*res[1][1]):.2f}")
