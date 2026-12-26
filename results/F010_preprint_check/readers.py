# Direct simulation of the paper's two-round reader R (both slot rules), of S, and of the mixture in Theorem 5.1.
import random
from fractions import Fraction as F
from formula import U,Us,H
random.seed(11)
def loss(a,j,t,n): return sum((F(1,2**(i+1))*max((a[i]-t) if i<=j else (t-a[i]),F(0)) for i in range(1,n+1)),F(0))
def slotdist(ob,t,n,rule):   # ob: {rank:value}; own implementation: count below, then rule inside the run containing t
    lo=max([i for i in ob if ob[i]<t]+[0]); hi=min([i for i in ob if ob[i]>=t and i>lo]+[n+1])
    l=ob.get(lo,F(0));h=ob.get(hi,F(1)); m=hi-lo-1
    if m==0 or h<=l or t<=l or t>=h:
        if t<=l: return {lo:F(1)}     # t==0
        return {lo if m==0 else hi-1:F(1)} if t>=h else {lo:F(1)}
    th=(t-l)/(h-l); W=(1-F(1,2**m))/2; Lj=[(1-F(1,2**j))/2 for j in range(m+1)]
    if rule=="det": 
        j=min(range(m+1),key=lambda j:max(Lj[j]*(1-th),(W-Lj[j])*th)); return {lo+j:F(1)}
    j=max(j for j in range(m) if Lj[j]<=W*th); p=(W*th-Lj[j])/(Lj[j+1]-Lj[j]); return {lo+j:1-p,lo+j+1:p}
def EL(a,ob,t,n,rule): return sum(p*loss(a,j,t,n) for j,p in slotdist(ob,t,n,rule).items() if p)
def R(a,n,K,V):
    A={i:a[i] for i in range(n+2)};P=[i for i in range(K,0,-2)];Js=[i for i in range(1,K+1) if i not in P]
    b={i:F(2**(i-1))/V(1) for i in Js};w={i:a[i+1]-a[i-1] for i in Js};b['T']=F(2**K)/V(n-K);w['T']=1-a[K]
    om=min(b,key=lambda i:w[i]/b[i]);Q=P+[i for i in Js if i!=om]+([K+1] if om!='T' else []);assert len(set(Q))==K
    return {i:a[i] for i in Q}
def Sslot(a,n,K,z,t):
    q={i:a[i] for i in list(range(1,K))+[K+1]}; o={i:(min(v,z) if i<K else max(v,z)) for i,v in q.items()};o[K]=z
    return slotdist(o,t,n,"rand")
def profile(n,K,V):
    u=[F(2**(i-1))/V(1) for i in range(1,K+1)]+[F(2**K)/V(n-K)];M=[F(0),F(0)]
    for x in u:M.append(max(M[-1],M[-2]+x))
    return [F(0)]+[M[i]/M[-1] for i in range(1,K+1)]+[F(1)]*(n-K+1)
tot=0;out=[]
for n in range(2,7):
  for K in range(1,n):
    for rule,V in(("det",U),("rand",Us)):
        D=H(n,K,V);w=F(0);x=profile(n,K,V)
        if rule=="rand":
            r=V(n-K-1)/2**(K+1);dl=min(D-r,2*D*(D-r))/2;bT=F(2**K)/V(n-K);z=1-D*bT;eta=D-r-dl/(2*D);eps=min(F(1),2*dl)/2
            bound=max(D-eps*eta,(1-eps)*(D-dl)+eps/2);assert bound<D and eta>0;wm=F(0);near=0
        for tr in range(260):
            d=random.choice([4,7,20,97]);
            if tr%3==0: a=[F(0)]+sorted(F(random.randint(0,d),d) for _ in range(n))+[F(1)]
            else:
                # perturb the paper's hard list, or complete a block of it to an endpoint
                a=x[:];i=random.randint(1,n);v=random.choice([a[i-1],a[i+1],a[i]]);a[i]=v
                if i>K:
                    for k in range(K+1,n+1):a[k]=random.choice([a[K],F(1)])
                if tr%3==1:
                    a=[min(F(1),max(F(0),y+F(random.randint(-3,3),4000))) for y in a];a[0]=F(0);a[-1]=F(1)
                a=[F(0)]+sorted(a[1:-1])+[F(1)]
            ob=R(a,n,K,V);g=sorted(set([F(0),F(1)]+list(ob.values())))
            for p,q in zip(g,g[1:]):
                for th in(F(0),F(1,2),F(2,5),F(4,11),F(8,23),F(1,3),F(13,20)):
                    t=p+(q-p)*th;e=EL(a,ob,t,n,rule);w=max(w,e);tot+=1
                    if rule=="rand":
                        s=sum(pp*loss(a,j,t,n) for j,pp in Sslot(a,n,K,z,t).items() if pp)
                        if e>D-dl: near+=1; assert s<=D-eta,(n,K)
                        mix=(1-eps)*e+eps*s;wm=max(wm,mix);assert mix<=bound
        assert w<=D
        out.append((n,K,rule,float(w/D))+((near,float(bound/D-1)) if rule=="rand" else ()))
print("evaluations",tot);[print(o) for o in out]
