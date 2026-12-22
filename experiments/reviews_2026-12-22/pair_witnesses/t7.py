import sys; sys.path.insert(0,sys.argv[1]); from rv import *
from fractions import Fraction as Fr
from scipy.optimize import linprog
# (A) uniform certificate from the paper's w*: K+1 conflicts, exact rationals
def U(m): return Fr(2**m-1,2*(3*2**m-2)) if m else Fr(0)
def Jk(k): return 0 if k<0 else 2**(k+1)//3
def F(n,K): x=Fr(1,2**(n-K)); return 1/(Fr(2**(K+1))*(4-3*x)/(1-x)+8*Jk(K-3))
def dex(a,b,lam):  # exact sup_t min_j max for a pair, rational
    n=len(a);br=sorted({Fr(0),Fr(1),*a,*b});best=Fr(0)
    def C(w,t):
        out=[];c=sum(l*max(t-x,0) for l,x in zip(lam,w));out.append(c)
        for l,x in zip(lam,w): c+=l*(x-t);out.append(c)
        return out
    for p,q in zip(br,br[1:]):
        L0=C(a,p)+C(b,p);L1=C(a,q)+C(b,q);cand={Fr(0),Fr(1)}
        for i in range(len(L0)):
            for j in range(i):
                den=(L1[i]-L0[i])-(L1[j]-L0[j])
                if den: 
                    z=(L0[j]-L0[i])/den
                    if 0<z<1: cand.add(z)
        for z in cand:
            v=[x+z*(y-x) for x,y in zip(L0,L1)];s=n+1;best=max(best,min(max(v[j],v[s+j]) for j in range(s)))
    return best
bad=0;cnt=0
for n in range(3,9):
    for K in range(2,n):
        f=F(n,K);s=8*f;w=[s*Jk(min(k-1,K)) for k in range(1,n+1)];lam=[Fr(1,2**(i+1)) for i in range(1,n+1)];ws=[]
        for k in range(1,K+1):
            lo=w[k-2] if k>1 else Fr(0);hi=w[k];a=w[:];b=w[:];a[k-1]=lo;b[k-1]=hi;ws.append(dex(a,b,lam))
        a=w[:K]+[w[K-1]]*(n-K);b=w[:K]+[Fr(1)]*(n-K);ws.append(dex(a,b,lam));cnt+=1;bad+=any(x!=f for x in ws)
print(f'(A) K+1 conflicts around w*: all weights exactly F(n,K) in {cnt-bad} of {cnt} cases 2<=K<n<=8')
# (B) randomised QUESTIONS break the pair formula inside F010: n=2, one read, fair coin a1 or a2, coin known to decoder
def val(W,lam,T,randslot):
    W=np.array(W,float);best=0
    for t in T:
        C=costs(W,lam,t);groups=[]
        for q in (0,1):
            for v in np.unique(W[:,q]): groups.append(np.flatnonzero(W[:,q]==v))
        if randslot:
            k=len(groups);m=len(W);A=np.zeros((m,3*k+1));A[:,-1]=-1
            for z,gp in enumerate(groups): A[gp,3*z:3*z+3]=C[gp]/2
            E=np.zeros((k,3*k+1));[E.__setitem__((z,slice(3*z,3*z+3)),1) for z in range(k)];v=linprog(np.r_[np.zeros(3*k),1],A_ub=A,b_ub=np.zeros(m),A_eq=E,b_eq=np.ones(k),bounds=[(0,None)]*(3*k+1)).fun
        else:
            v=9
            for ch in itertools.product(range(3),repeat=len(groups)):
                l=np.zeros(len(W))
                for c,gp in zip(ch,groups): l[gp]+=C[gp,c]/2
                v=min(v,l.max())
        best=max(best,v)
    return best
T=np.linspace(0,1,49)
for lam in ((1,1),(.25,.125)):
    lam=np.array(lam,float)
    for W in ([(0,0),(0,1),(1,1)],[(.2,.3),(.2,.8),(.7,.8)]):
        for rs in (0,1): print('(B) lam',lam,W,'random slot' if rs else 'fixed slot','three lists %.4f'%val(W,lam,T,rs),'largest pair %.4f'%max(val([W[i],W[j]],lam,T,rs) for i,j in ((0,1),(0,2),(1,2))))
# (C) tightness of 2 delta inside F010; n=2, one read
G=[(0,.5),(.5,.5),(0,1)]
for e in (.01,.1):
    def tab(l):
        X=np.array(G,float);d=dpairs(X,np.array(l),np.array([0,.5,1.]));I,J=pairs(3);return {(i,j):v for i,j,v in zip(I,J,d)}
    s,t=tab((1,1)),tab((1+e,1-e));de=max(abs(s[k]-t[k]) for k in s);r1=lambda d:max([d[k] for k in d if G[k[0]][0]==G[k[1]][0]]);r2=lambda d:max([d[k] for k in d if G[k[0]][1]==G[k[1]][1]])
    print(f'(C) eps {e}: source read1 {r1(s):.4f} read2 {r2(s):.4f}; target {r1(t):.4f} {r2(t):.4f}; delta {de:.4f}; excess of the worse tie {abs(r1(t)-r2(t)):.4f}, 2delta {2*de:.4f}')
