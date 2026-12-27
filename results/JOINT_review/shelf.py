"""Reviewer's own derivation and test of CLUES_TOGETHER section 3 (v = 1). Own code.
Names arrive while the pairs are tried in an order by lot; time runs 0..1.  Wrong pairs per answer: L = e m^2 / N."""
import numpy as np, math
g=np.random.default_rng(2026); t=(np.arange(20000)+.5)/20000
def lot(L):   # right pair there: chance that another given answer is tried before the true one; mean time of the true one
    d=np.exp(-L*t)*(1+L*(1-t)); return 1-(np.exp(-L*t)*d).mean(), ((1-t)*np.exp(-L*t)).mean()
def cnt(L):   # all joined first, answers in order of how many pairs name them
    K=int(L+12*L**.5+15); k=np.arange(K); lp=-L+k*math.log(L)-np.array([math.lgamma(x+1) for x in k]); q=np.exp(lp); up=1-np.cumsum(q); return float((q[:-1]*(up[1:]+q[1:]/2)).sum())
def printed(m,N,T,l,j,e): h=(m/T)**2; M=e*m*m; return h*(N-M)/2-2*m*l-j*M*(1-h/2)
def coded(m,N,T,l,j,e): h=(m/T)**2; M=h+e*(m*m-h); D=N*(1-np.exp(-e*m*m/N)); return h*(N-D)/2-2*m*l-j*((1-h)*M+h*(M+1)/2)
def exact(m,N,T,l,j,e,how="game"):
    h=(m/T)**2; w=e*m*m; L=w/N; P,s=lot(L); stop0=N*(1-math.exp(-L))  # joins until an accidental hit when the right pair is not there
    if how=="game": return h*(N-1)*(.5-P)-2*m*l-j*(h*(1+w*s)+(1-h)*stop0)
    if how=="look one by one": return h*(N-1)*(.5-P)-l*(m+m*(h*s+(1-h)*(1-math.exp(-L))/L))-j*(h*(1+w*s)+(1-h)*stop0)
    if how=="count": return h*(N-1)*(.5-cnt(L))-2*m*l-j*w
def sim(m,N,T,l,j,e,n=40000):
    """whole games; the difference to 'no shelf' only through its known mean, both cases (pair there or not) weighted exactly"""
    h=(m/T)**2; R=[]
    for there in (1,0):
        x=np.empty(n)
        for i in range(n):
            w=g.binomial(m*m-there,e); a=g.integers(0,N,w+there); y=0
            if there: a[g.integers(w+1)]=y
            hit=np.flatnonzero(a==y); s=hit[0] if len(hit) else len(a); tr=len(np.unique(a[:s])); x[i]=j*(s+(len(hit)>0))+tr+(1 if len(hit) else (N-tr+1)/2)
        R.append((x.mean(),x.std()/n**.5))
    return (N+1)/2-2*m*l-h*R[0][0]-(1-h)*R[1][0], 2*math.hypot(h*R[0][1],(1-h)*R[1][1])
print("A. gain: printed formula | formula in the program | mine | whole games (+- 2 se).   e m^2 / N in brackets")
for N,T,l,j,e,ms in ((1000,100,.1,.01,.01,(50,100)),(1000,300,.1,.01,.001,(100,300)),(1000,300,.1,.01,.1,(50,80,99)),(400,60,.2,.02,.05,(10,30,60)),(300,25,.05,.01,1,(5,10,15,17)),(2000,40,.3,.05,1,(5,20,30,40))):
    for m in ms:
        s=sim(m,N,T,l,j,e,20000 if e*m*m<500 else 6000); a=(m,N,T,l,j,e); print(f"  N {N} T {T} l {l} j {j} e {e} m {m:3d} ({e*m*m/N:.2f}): {printed(*a):8.2f} | {coded(*a):8.2f} | {exact(*a):8.2f} | {s[0]:8.2f} +- {s[1]:.2f}")
print("B. saving in checks when the right pair is there, share of the most possible (N/2): printed, order by lot, order by count")
for L in (.1,.25,.5,1,2,5,10,100): print(f"  pairs per answer {L:6}: {max(-9,1-L):6.2f}  {1-2*lot(L)[0]:.2f}  {1-2*cnt(L):.2f}")
print("C. 'a loss at every size', T 300, e .1, look .1, join .01: best size for each way of playing the same shelf")
for how in ("game","look one by one","count"):
    v=[(exact(m,1000,300,.1,.01,.1,how),m) for m in range(1,301)]; print("  ",how,"best gain %.2f at m = %d"%max(v), "| without price of joins: %.2f at m = %d"%max((exact(m,1000,300,.1,0,.1,how),m) for m in range(1,301)))
print("   printed formula, best over m:", "%.2f at %d"%max((printed(m,1000,300,.1,.01,.1),m) for m in range(1,301)), "| without joins %.2f at %d"%max((printed(m,1000,300,.1,0,.1),m) for m in range(1,301)))
print("D. HIDDEN hinge, e = 1 (nothing visible): does searching pay?")
for N,T,l,j in ((1000,30,.1,.01),(1000,100,.1,.01),(1000,30,.1,1),(1000,10,1,.1)):
    v=[(max(exact(m,N,T,l,j,1,h) for h in("game","look one by one","count")),m) for m in range(1,T+1)]; b=max(v); print(f"   N {N} T {T} look {l} join {j}: best gain {b[0]:.1f} of {N/2:.0f} at m = {b[1]}; game by lot {'%.1f +- %.1f'%sim(b[1],N,T,l,j,1,4000)}")
print("E. borders. first m with gain > 0 (mine, best game order by lot) against 4lT^2/N, and against 4lT^2/(N-2jeT^2)")
for N,T,l,j,e in ((1000,100,.5,.01,.01),(1000,300,.1,.01,.001),(1000,100,.5,.05,1),(1000,100,.2,.03,.5),(5000,200,.3,.05,.1)):
    f=[m for m in range(1,T+1) if exact(m,N,T,l,j,e)>0]; d=N-2*j*e*T*T; print(f"   N {N} T {T} l {l} j {j} e {e}: first {f[0] if f else None}; {4*l*T*T/N:.0f}; {4*l*T*T/d if d>0 else float('inf'):.0f}")
print("F. worth of one more note of each sort: where does it stop growing?  (law: e m^2 = N/6 in the printed formula)")
for N,T,l,j,e in ((1000,100,.1,0,1),(1000,100,.1,0,.1),(1000,100,.1,0,.01)):
    v=np.array([exact(m,N,T,l,j,e) for m in range(1,T+1)]); d=np.diff(v); k=int(d.argmax())+1; z=[i+1 for i in range(k,len(d)) if d[i]<0]; print(f"   e {e}: grows up to m = {k} (e m^2/N = {e*k*k/N:.2f}; sqrt(N/6e) = {(N/6/e)**.5:.0f}), falls below 0 at m = {z[0] if z else None}")
print("G. pairwise finder of quality a: wrong pairs ahead of the right one = (1-a) W; visible hinge of U values: W/(2U). a = .9 is U =",1/(2*.1),"; shelf stretch sqrt(U) = %.2f, not %.2f; .86 -> U %.1f, .92 -> U %.1f"%(5**.5,10**.5,1/(2*.14),1/(2*.08)))
print("H. chains over a shelf of m notes a step: whole wrong paths against DIFFERENT last notes reached (e m = 2 and 5, k = 8)")
for m,em in ((50,2),(200,2),(50,5),(200,5)):
    A=[];B=[]
    for _ in range(200):
        v=np.zeros(m); v[0]=1
        for s in range(8):
            G=g.random((m,m))<em/m; v=v@G
            v[0]+=1  # the right chain goes on
        A.append(v.sum()-1); B.append((v>0).sum()-1)
    print(f"   m {m} e*m {em}: paths {np.mean(A):.0f} (formula {sum(em**s for s in range(1,9)):.0f}), different last notes {np.mean(B):.0f}")
