import numpy as np, math
from math import log, sqrt
rng=np.random.default_rng(5)
ph=lambda x: np.exp(-np.asarray(x)**2/2)/sqrt(2*math.pi)
erfv=np.vectorize(math.erf); Ph=lambda x:.5*(1+erfv(np.asarray(x)/sqrt(2)))
print('C. CHOOSING THE BEST OF k WAYS, one round = every way once, stop at certainty 1-a')
def rounds(gaps,a,n=6000,sig=2.):
    # way 0 best with mean 0, others mean -gap; unknown which permutation: Bayes with flat prior over the permutations is costly,
    # so equal gaps -> exact posterior exp(gap*S/sig^2)
    g=gaps[0]; k=len(gaps)+1; S=np.zeros((n,k)); mu=np.r_[0,-np.array(gaps)]; cnt=0; wrong=0
    while len(S):
        cnt+=len(S); S=S+mu+rng.normal(0,sig,S.shape); z=g*S/sig**2; z-=z.max(1,keepdims=True); p=1/np.exp(z).sum(1); done=p>=1-a
        wrong+=np.sum(S[done].argmax(1)!=0); S=S[~done]
    return cnt/n, wrong/n
for a in (.1,1e-2,1e-4,1e-8,1e-16,1e-32):
    x,ex=rounds([1.]*10,a); y,ey=rounds([1.]*3,a); print(f'  a={a:g}: 11 ways {x:.2f} rounds (err {ex:.4f}), 4 ways {y:.2f} (err {ey:.4f}); rounds saved {x-y:.2f}, share {1-y/x:.3f}; share counted in single tests {1-4*y/(11*x):.3f}  (7/11={7/11:.3f})')
print('  unequal: one hard rival (gap .5) kept, 7 easy rivals (gap 3) ruled out; known gaps, way 0 against each (pairwise bars), rounds:')
def rounds2(gaps,a,n=6000,sig=2.):
    gaps=np.array(gaps); L=np.zeros((n,len(gaps))); cnt=0; bar=log(len(gaps)*(1-a)/a)
    while len(L): cnt+=len(L); e0=rng.normal(0,sig,(len(L),1)); e=rng.normal(0,sig,L.shape); L=L+gaps*(gaps+e0-e)/sig**2; L=L[~(L>=bar).all(1)]
    return cnt/n
for a in (.1,1e-2,1e-4,1e-8,1e-16):
    x=rounds2([.5,1.5,1.5]+[3.]*7,a); y=rounds2([.5,1.5,1.5],a); print(f'  a={a:g}: {x:.1f} -> {y:.1f}, saved {x-y:.2f}, share {1-y/x:.3f}')
print('D. NORMAL, rival may stop when he likes; price c per try; worth = total cost saved / c, against n*')
z,w=np.polynomial.hermite_e.hermegauss(41); w=w/w.sum(); g=np.linspace(-8,8,3201)
def dp(s2,sig2,c,nmax):
    V=lambda n:1/(1/s2+n/sig2); reg=lambda m,v: np.sqrt(v)*ph(m/np.sqrt(v))-np.abs(m)*Ph(-np.abs(m)/np.sqrt(v)); W=reg(g,V(nmax)); out={}
    for n in range(nmax-1,-1,-1):
        sd=sqrt(V(n)-V(n+1)); cont=c+sum(wi*np.interp(g+sd*zi,g,W) for wi,zi in zip(w,z)); W=np.minimum(reg(g,V(n)),cont); out[n]=W
    return out
for c in (.03,.01,.003,.001,.0003):
    o=dp(1.,4.,c,250); r=[]
    for mu in (0.,.7): a=np.interp(mu,g,o[0]); b=sum(wi*np.interp(mu+sqrt(.5)*zi,g,o[4]) for wi,zi in zip(w,z)); r.append(round(float((a-b)/c),3))
    print(f'  c={c}: worth {r} for mean 0 and .7, n* = 4')
print('E. REHEARSAL')
def np_(n,sig2,b2,r):
    u=b2+sig2/n; U=u/(1+r*u); return sig2/(U-b2) if U>b2*(1+1e-13) else math.inf
bad=0
for _ in range(20000):
    sig2,b2,r=np.exp(rng.uniform(-2,2,3)); n0=sig2*(1-r*b2)/(r*b2**2)
    if n0>0:
        bad+= not(math.isfinite(np_(n0*.99,sig2,b2,r)) and np_(n0*1.01,sig2,b2,r)==math.inf); q=[np_(n0*f,sig2,b2,r)-n0*f for f in (.1,.3,.6,.9)]; bad+= not all(x<y for x,y in zip(q,q[1:]))
        bad+= abs(np_(1e-9,sig2,b2,r)/(sig2*r/(1-r*b2))-1)>1e-4
    else: bad+= np_(1e-9,sig2,b2,r)<math.inf
print('  n0, growth and r b2>=1 (no tries replace it even from zero in hand): violations in 20000 random cases',bad)
def prec(n,sig2,b2,w,c):  # precision about d from rehearsal mean and relation y=d+e, var e=w, cov(e,lasting error)=c ; generic least squares
    C=np.array([[b2+sig2/n,c],[c,w]]); return np.ones(2)@np.linalg.solve(C,np.ones(2))
def np2(n,sig2,b2,w,c):
    p=prec(n,sig2,b2,w,c); return sig2/(1/p-b2) if 1/p>b2*(1+1e-10) else math.inf
sig2,b2,wv=4.,.5,1/.6
print('  correlated errors (noise 4, b2 .5, relation error variance 1/.6): tries saved n\'-n at n = 1,5,10,18,20,100,10000')
for c in (-.3,0.,.25,.45,.5,.7):
    print(f'   cov {c} (corr {c/sqrt(b2*wv):.2f}):',[round(np2(n,sig2,b2,wv,c)-n,2) for n in (1,5,10,18,20,100,10000)], 'precision gain at n=1e9:',round(prec(1e9,sig2,b2,wv,c)-1/b2,5))
print('   fixed number predicted when cov = b2: noise/(w-b2) =',round(sig2/(wv-b2),4))
print('  loss saved by the relation, s2=1,t2=.5,b2=.5,noise 1 (n0=2), mean 0')
L=lambda V: (1-math.sqrt(1-V))*.3989423
for n in (1,2,3,10,100,10**6):
    P=1/(.5+1/n); a=L(1/(1+P)); b=L(1/(2+P)); print(f'   n={n}: loss alone {a:.4f}, with relation {b:.4f}, saved {a-b:.4f}, worth in tries {np_(n,1.,.5,1.)-n:.2f}; loss alone with endless rehearsal {L(1/3):.4f}; remaining loss with relation and endless rehearsal {L(1/4):.4f}')
