import numpy as np, math
from math import log, exp, sqrt, tanh
rng=np.random.default_rng(77)
ph=lambda x: np.exp(-np.asarray(x)**2/2)/sqrt(2*math.pi)
Ph=np.vectorize(lambda x:.5*(1+math.erf(x/sqrt(2))))
G=lambda mu,v: mu*Ph(mu/np.sqrt(v))+np.sqrt(v)*ph(mu/np.sqrt(v))   # E max(guess,0)
print('A. NORMAL')
v=np.linspace(.01,1,400)
print(' min increment of gain on v grid, by mean:',{m:float(f'{np.min(np.diff(G(m,v))):.2e}') for m in (0,.5,-1,2,-3)})
# relation + k tries against k+n* tries, own simulation, regret and wrong-choice rate
N=2_000_000
for mu,s2,t2,sig2,k in ((.3,1.,.5,4.,0),(.3,1.,.5,4.,3),(-.8,2.,.9,3.,5)):
    ns=sig2*(1/t2-1/s2); d=mu+rng.normal(0,sqrt(s2),N)
    R2=1-t2/s2; m=mu+R2*(d-mu)+rng.normal(0,sqrt(R2*t2),N)
    def post(m0,V0,n): 
        if n==0: return m0
        x=d+rng.normal(0,sqrt(sig2/n),N); w=(n/sig2)/(1/V0+n/sig2); return m0+w*(x-m0)
    a=post(m,t2,k); b=post(mu,s2,k+ns); c=post(mu,s2,k+3*ns)
    f=lambda g:(round(float(np.mean(np.maximum(d,0)-np.where(g>0,d,0))),5),round(float(np.mean((g>0)!=(d>0))),5))
    print(f'  mu {mu} n*={ns:.3f} k={k}: (regret, wrong) relation+k {f(a)}  k+n* tries {f(b)}  control k+3n* {f(c)}')
print('B. TWO STATES, stop at certainty')
def EN(l,u,A):   # start log odds l, step u, bars +-A, expected tries and error; posterior mixture
    if abs(l)>=A-1e-9: return 0.,1/(1+exp(abs(l)))
    lo=math.floor((l+A)/u+1e-9) ; hi=math.floor((A-l)/u+1e-9)
    pos=[l+i*u for i in range(-lo-1,hi+2)]; pos=[x for x in pos]
    ins=[i for i,x in enumerate(pos) if abs(x)<A-1e-9]; p=exp(u)/(1+exp(u)); n=len(ins); M=np.eye(n); b=np.ones(n); e=np.zeros(n)
    for r,i in enumerate(ins):
        q=1/(1+exp(-pos[i])); up=q*p+(1-q)*(1-p)
        for j,w in ((i+1,up),(i-1,1-up)):
            if j in ins: M[r,ins.index(j)]-=w
            else: e[r]+=w/(1+exp(abs(pos[j])))
    s=np.linalg.solve(M,np.c_[b,e]); z=ins.index(lo+1); return s[z]
def withrel(rel,u,A):
    t=e=J=0
    for a,b in rel:
        l=log(a/b); w=(a+b)/2; x=EN(l,u,A); t+=w*x[0]; e+=w*x[1]; J+=(a-b)*l/2
    return t,e,J
u=log(1.5); D=.2*u
rel=[(.3375,.1),(.1875,.1875),(.475,.7125)]
print(' unequal outcomes +3,0,-1 units on the lattice; J/D =',round(withrel(rel,u,3*u)[2]/D,4))
for K in (1,2,3,4,8,20,39):
    a=EN(0,u,K*u); b=withrel(rel,u,K*u); print(f'   bar {K}: alone {a[0]:.4f} err {a[1]:.2e} | with {b[0]:.4f} err {b[1]:.2e} | saved {a[0]-b[0]:.4f}')
for q in (.65,.72):
    rel=[(q,1-q),(1-q,q)]; J=withrel(rel,u,9*u)[2]
    print(f' relation right {q}, off the lattice, J/D={J/D:.3f}; saved at bars (units)',{K:round(float(EN(0,u,K*u)[0]-withrel(rel,u,K*u)[0]),3) for K in (3,5,10,20,30)}, 'fractional bars',{K:round(float(EN(0,u,K*u)[0]-withrel(rel,u,K*u)[0]),3) for K in (3.3,5.3,10.3,20.3,5.7,10.7,20.7)})
def best(W,l0,p=.6,M=60,T=4000):
    k=np.arange(-M,M+1); po=1/(1+1.5**(-k.astype(float))); S=W*np.minimum(po,1-po); V=S.copy(); up=po*p+(1-po)*(1-p)
    for _ in range(T): V[1:-1]=np.minimum(S[1:-1],1+up[1:-1]*V[2:]+(1-up[1:-1])*V[:-2])
    return V[M+l0]
print(' best plan at a price W per wrong answer, relation = 2 agreeing tries (J/D 3.8462); total saved:',{W:round(float(best(W,0)-best(W,2)),4) for W in (3,10,20,30,50,100,300,3000)})
print(' FIXED number of tries (no early stop): tries saved at equal error, against J/D and ratio of -ln Bhattacharyya')
def errfix(n,p,l):   # l prior units of evidence from relation symmetric
    r=p/(1-p); q=r**l/(1+r**l); e=0
    for i in range(n+1):
        c=math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)
        A=[exp(c+i*log(p)+(n-i)*log(1-p)),exp(c+i*log(1-p)+(n-i)*log(p))]
        for x,y in ((q,1-q),(1-q,q)): e+=.5*min(A[0]*x,A[1]*y)
    return e
for p in (.6,.9):
    for j in (1,3):
        r=p/(1-p); q=r**j/(1+r**j); jd=j*(2*q-1)/(2*p-1); bc=log(2*sqrt(q*(1-q)))/log(2*sqrt(p*(1-p)))
        out=[]
        for n in ((20,100,400) if p==.6 else (10,40,100)):
            t=log(errfix(n,p,j)); m=n
            g=lambda m:(log(errfix(m,p,0))+log(errfix(m+1,p,0)))/2   # smooth the odd/even step
            while g(m)>t: m+=1
            out.append((n,round(m+.5-(g(m)-t)/(g(m)-g(m-1))-n,2)))
        print(f'   p {p} relation={j} tries: J/D {jd:.3f}, Bhattacharyya ratio {bc:.3f}, measured (n, saved) {out}')
print(' UNEQUAL tries: P_A=(.2,.8) P_B=(.01,.99); relation P_A=(.9,.1) P_B=(.5,.5)')
kl=lambda P,Q:sum(a*log(a/b) for a,b in zip(P,Q))
PA,PB,RA,RB=(.2,.8),(.01,.99),(.9,.1),(.5,.5)
DA,DB,JA,JB=kl(PA,PB),kl(PB,PA),kl(RA,RB),kl(RB,RA)
print(f'   D {DA:.4f} {DB:.4f}  J {JA:.4f} {JB:.4f}  pooled J/D {(JA+JB)/(DA+DB):.3f}  mean of the two ratios {(JA/DA+JB/DB)/2:.3f}')
def sim(P,R,sign,A,n=300000):
    l=np.zeros(n)
    if R is not None: h=rng.random(n)<R[0]; l=np.where(h,log(RA[0]/RB[0]),log(RA[1]/RB[1]))
    N=0.; act=l[np.abs(l)<A]; cnt=0
    while len(act): cnt+=len(act); act=act+np.where(rng.random(len(act))<P[0],log(PA[0]/PB[0]),log(PA[1]/PB[1])); act=act[np.abs(act)<A]
    return cnt/n
for a in (1e-2,1e-4,1e-8):
    A=log((1-a)/a); x=[sim(PA,None,1,A)-sim(PA,RA,1,A), sim(PB,None,-1,A)-sim(PB,RB,-1,A)]; print(f'   a={a:g}: saved in A {x[0]:.3f} (J_A/D_A {JA/DA:.3f}), in B {x[1]:.3f} (J_B/D_B {JB/DB:.3f}), mean {sum(x)/2:.3f}')
