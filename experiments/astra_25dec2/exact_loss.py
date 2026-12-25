"""EXACT_LOSS (25 December 2026, after Astra's second review).  How much does it cost to use the map of cheapest methods of field B in field A, at the WORST of all price mixtures, not only at 231 of them?
Own method, not Astra's program: the price triangle is cut by one straight line after the other (polygon clipping in exact fractions); the region where B's map names method i is a polygon; the loss of i against any rival is a ratio of two linear functions, so its maximum sits in a corner.
python3 exact_loss.py check                                   Astra's examples and self-tests
python3 exact_loss.py run KIND WINNERS PAIRS SEED             the unrelated pairs of carry_map.py once more (same random numbers), grid and exact side by side"""
import sys,os,itertools as it
from fractions import Fraction as F
ARG=sys.argv[1:]; sys.argv=['carry_map.py']+(ARG[1:] if ARG and ARG[0]=='run' else ['spread1','3','1','1']); sys.path.insert(0,'experiments/astra_25dec'); import carry_map as cm, numpy as np
T0=[(F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1))]
dot=lambda a,b:a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def clip(P,h):
    """part of polygon P where dot(h,p) <= 0; a side or a corner lying on the line is kept"""
    if len(P)==1: return P if dot(h,P[0])<=0 else []
    out=[]
    for i in range(len(P)):
        p,q=P[i],P[(i+1)%len(P)]; a,b=dot(h,p),dot(h,q)
        if a<=0: out.append(p)
        if (a<0<b) or (b<0<a): t=a/(a-b); out.append(tuple(x+t*(y-x) for x,y in zip(p,q)))
    r=[]
    for p in out:
        if p not in r: r.append(p)
    return r
fr=lambda M:[tuple(F(x) for x in r) for r in M]
def inside(W):
    """the price mixtures in which no price is more than e^(W/2) times another: a hexagon that lies wholly inside the range of carry_map's 231 prices, so a loss found there is a hole BETWEEN them, not beyond their edge"""
    P=T0; m=F(float(np.exp(W/2)))
    for i in range(3):
        for j in range(3):
            if i!=j: h=[F(0)]*3; h[i]=F(1); h[j]=-m; P=clip(P,tuple(h))
    return P
def region(B,i,P=T0):
    for j in range(len(B)):
        if j!=i and P: P=clip(P,tuple(x-y for x,y in zip(B[i],B[j])))
    return P
def loss(A,B,P=T0):
    """largest relative extra cost in A if B's winner is used (row i of B = row i of A), with the price where it happens"""
    A,B=fr(A),fr(B); best=(F(-1),None,None)
    for i in range(len(B)):
        for p in region(B,i,P):
            c=dot(A[i],p)/min(dot(r,p) for r in A)-1
            if c>best[0]: best=(c,i,p)
    return best
def single(A): A=fr(A); return min(max(dot(A[i],p)/min(dot(r,p) for r in A)-1 for p in T0) for i in range(len(A)))
def same(A,B): A,B=fr(A),fr(B); return all(sorted(region(A,i))==sorted(region(B,i)) for i in range(len(A)))
def fit(A,B,steps=(1.,.33,.11,.04)):
    """carry_map.loss, unchanged in its arithmetic, but it also returns the names and units it settled on"""
    LP=cm.LP; cA=LP@A.T; rel=cA/cA.min(1,keepdims=True)-1; k=len(A); r=np.arange(len(LP)); g=np.array(list(it.product(range(-5,6),repeat=2)))*1.0; best=(9e9,)
    for q in it.permutations(range(3)):
        Bq=B[:,q]; cand=[(9e9,None,np.zeros(2))]; L=g
        for z,step in enumerate(steps):
            s=np.exp(np.c_[L,np.zeros(len(L))]); w=np.einsum('kc,mc,nc->mnk',Bq,s,LP).argmin(2); top=[]
            for p in it.permutations(range(k)): m=rel[r[None],np.array(p)[w]].max(1); i=int(m.argmin()); top.append((m[i],p,L[i]))
            top.sort(key=lambda t:t[0]); cand=sorted(cand+top[:4],key=lambda t:t[0])[:4]
            if z+1<len(steps): L=np.concatenate([c[2]+steps[z+1]*np.array(list(it.product(range(-3,4),repeat=2))) for c in cand[:4]])
        if cand[0][0]<best[0]: best=(cand[0][0],q,cand[0][1],cand[0][2])
    return best,rel.max(0).min()
def exact_at(A,B,q,p,L,P=T0):
    C=(B[:,q]*np.exp(np.r_[L,0.])); D=np.empty_like(C); D[list(p)]=C      # method j of B is called p[j] in A
    return float(loss(A,D,P)[0])
def refit(A,B,q,p,L):
    """units moved step by step to lower the exact loss, names kept: a better fit than the grid's, still perhaps not the best"""
    L=np.array(L,float); v=exact_at(A,B,q,p,L); s=.5
    while s>.02:
        c=[(exact_at(A,B,q,p,L+s*np.array(d)),d) for d in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1))]; m=min(c)
        if m[0]<v-1e-12: v=m[0]; L=L+s*np.array(m[1])
        else: s/=2
    return v
if ARG[0]=='check':
    f=F; A=((f(1,1000),f(1,10**9),f(12000000)),(f(1,10),f(10000000),f(1,10**9)),(f(10000),f(100),f(250,3))); B=((A[1][0],)+A[0][1:],(A[0][0],)+A[1][1:],A[2])
    for W in(8,12,16):
        P=np.exp(W*cm.G); i=(P@np.array(A,float).T).argmin(1); j=(P@np.array(B,float).T).argmin(1); print('grid',W,'| methods that win somewhere',len(set(i)),'| prices with another winner',int((i!=j).sum()),'of',len(P))
    v,i,p=loss(A,B); print('exact: same map',same(A,B),'| largest loss %.2f'%float(v),'at prices',['%.6f'%float(x) for x in p]); p=T0[0]; r=[dot(a,p) for a in A]; b=[dot(a,p) for a in B]; print('only work costs: cheapest by map B is method',b.index(min(b)),', it costs %g times the cheapest'%float(r[b.index(min(b))]/min(r)))
    for W in(8,12,16): print('inside the range of the grid (prices at most %.0f times apart): exact largest loss %.4f'%(np.exp(W/2),float(loss(A,B,inside(W))[0])))
    for e in(6,8,9,10,11,12): p=(1-f(2,10**e),f(1,10**e),f(1,10**e)); r=[dot(a,p) for a in A]; b=[dot(a,p) for a in B]; print('work against each of the others 10^%d : 1 | borrowed method costs %.2f times the cheapest'%(e,float(r[b.index(min(b))]/min(r))))
    p=(f(9999999,10**7),f(1,2*10**7),f(1,2*10**7)); r=[dot(a,p) for a in A]; b=[dot(a,p) for a in B]
    I=((0,4,4),(1,2,3),(5,0,5)); J=((0,8,8),(3,2,5),(7,0,7)); print("Astra's first pair: same map",same(I,J)); S=((1,1,1),(1,2,2)); D=((1,1,1),(2,1,2)); print('pair with a method that only ties: same map',same(S,D),'| its region',region(fr(S),1),region(fr(D),1))
    R=np.random.default_rng(5); bad=0; bigger=0                   # self-test: against 60,000 random prices no loss may be larger than the exact one, and the exact one must be reached at its own price
    for _ in range(60):
        A=R.integers(1,30,(4,3)); B=R.integers(1,30,(4,3)); v,i,p=loss(A,B); Q=R.dirichlet((.3,.3,.3),1000); Q=np.r_[Q,np.eye(3)]; a=Q@A.T; b=Q@B.T; tie=b<=b.min(1,keepdims=True)*(1+1e-12); m=((a/a.min(1,keepdims=True)-1)*tie).max(); bad+=m>float(v)+1e-9; bigger+=float(v)>m+1e-9; U=[int(x) for x in R.integers(1,9,1)]*3; bad+=not same(A,A*U[0]); bad+=float(loss(A,A)[0])!=0
    print('self-test: 60 random pairs, violations',bad,'| exact loss above every sampled one in',bigger)
else:
    kind,k,N,seed=ARG[1],int(ARG[2]),int(ARG[3]),int(ARG[4]); A=cm.draw(); U=np.exp(cm.R.normal(size=3)); cm.R.permutation(k); cm.R.permutation(3)      # the random numbers the control of carry_map.py used up
    rows=[]; HX=inside(cm.W)
    for n in range(N):
        A,B=cm.draw(),cm.draw(); (g,q,p,L),s=fit(A,B); e=exact_at(A,B,q,p,L); rows.append((g,exact_at(A,B,q,p,L,HX),e,refit(A,B,q,p,L),s,float(single(A))))
    x=np.array(rows); print(kind,k,'winners',N,'unrelated pairs, seed',seed)
    for c,t in enumerate(('231 prices, as published','same fit, every price inside the grid\'s range','same fit, every price','units fitted again, every price')): print('  %-46s loss at most 5%%: %4.1f%%  10%%: %4.1f%%  20%%: %4.1f%% | median largest loss %.2f'%(t,*(100*(x[:,c]<=z).mean() for z in(.05,.1,.2)),np.median(x[:,c])))
    print('  best single method: median largest loss on the grid %.2f, every price %.2f | borrowed map better than it: grid %.0f%%, every price (refitted) %.0f%%'%(np.median(x[:,4]),np.median(x[:,5]),100*(x[:,0]<x[:,4]).mean(),100*(x[:,3]<x[:,5]).mean()),flush=True)
