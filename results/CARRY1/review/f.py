# leaf losses straight from the definition, no run formula; random states, random weights
import numpy as np, itertools as it, random
from scipy.optimize import linprog
from own import cval
random.seed(5)
def comps(known,mid=True):  # all sorted completions on the levels lo, (middle), hi of each gap
    n=len(known);lo=[max([k for k in known[:i+1] if k is not None],default=0.) for i in range(n)];hi=[min([k for k in known[i:] if k is not None],default=1.) for i in range(n)]
    lev=[sorted({l,h,(l+h)/2,l+(h-l)*.3}) if mid else sorted({l,h}) for l,h in zip(lo,hi)]
    return np.array([a for a in it.product(*lev) if all(a[i]<=a[i+1] for i in range(n-1))]),lo,hi
def costs(A,t,w): 
    n=len(w);return np.stack([(w[:j]*np.maximum(0,A[:,:j]-t)).sum(1)+(w[j:]*np.maximum(0,t-A[:,j:])).sum(1) for j in range(n+1)],1)
def rr(known):
    n=len(known);i=0;o=[]
    while i<n:
        if known[i] is None:
            j=i
            while j<n and known[j] is None:j+=1
            o.append((i,j,known[i-1] if i else 0.,known[j] if j<n else 1.));i=j
        else:i+=1
    return o
bad=[0]*5;tests=0
for _ in range(300):
    n=random.choice([3,4,5]);w=np.array(random.choice([[2.**-(i+2) for i in range(n)],[.25/3**i for i in range(n)],[.25*(2/3)**i for i in range(n)],[.125]*n,sorted([random.random() for _ in range(n)],reverse=True),[random.random() for _ in range(n)]]))
    k=random.randint(0,n-1);S=sorted(random.sample(range(n),k));v=sorted(random.random() for _ in S);known=[None]*n
    for i,x in zip(S,v):known[i]=x
    A,lo,hi=comps(known);R=rr(known);tests+=1
    form=max([cval(w[i:j])*(h-l) for i,j,l,h in R]);T=np.concatenate([np.linspace(0,1,601)]+[l+(h-l)*np.array([p/(p+q) for p in np.concatenate([[0],np.cumsum(w[i:j])]) for q in np.cumsum(w[i:j][::-1])]) for i,j,l,h in R])
    br=max(costs(A,t,w).max(0).min() for t in T); bad[0]+=abs(br-form)>1e-9
    # random slot: LP at each threshold (few), sup compared
    mixf=max(w[i:j].sum()*(h-l)/4 for i,j,l,h in R)
    if tests<=60:
        best=0
        for t in [ (l+h)/2 for _,_,l,h in R]+[random.random() for _ in range(6)]:
            c=costs(A,t,w);m=n+1;r=linprog([0]*m+[1],A_ub=np.hstack([c,-np.ones((len(c),1))]),b_ub=np.zeros(len(c)),A_eq=[[1]*m+[0]],b_eq=[1],bounds=[(0,None)]*(m+1));best=max(best,r.fun)
        bad[1]+=abs(best-mixf)>1e-8
    tau=random.random();P=lambda i,j:np.concatenate([[0],np.cumsum(w[i:j])])
    kt=max([0]+[min(max(p*(h-tau),(P(i,j)[-1]-p)*(tau-l)) for p in P(i,j)) for i,j,l,h in R if l<tau<h]);bad[2]+=abs(costs(A,tau,w).max(0).min()-kt)>1e-9
    s=A@w;bad[3]+=abs((s.max()-s.min())/2-sum(w[i:j].sum()*(h-l)/2 for i,j,l,h in R))>1e-9
    bad[4]+=abs(max((w*(A.max(0)-A.min(0))/2))-max(w[i:j].max()*(h-l)/2 for i,j,l,h in R))>1e-9
print('states',tests,'disagreements: insertion',bad[0],'random slot (60 states)',bad[1],'known threshold',bad[2],'sum',bad[3],'reconstruction',bad[4])
# slot rule really kept: smallest case, no reading at all / one reading, weights 1/2 -> 1/3
def kept(wo,wn,N=200001):
    t=np.linspace(0,1,N);f=lambda w:(lambda P:np.maximum(P[:,None]*(1-t),(P[-1]-P[:,None])*t))(np.concatenate([[0],np.cumsum(w)]))
    a,b=f(wo),f(wn);return b[a.argmin(0),np.arange(N)].max(),b.min(0).max()
a,b=kept([2,1],[3,1]);print('two unread values, slot rule kept, weights 1/2 -> 1/3: loss ratio %.4f, while the bound (one leaf) says 1'%(a/b))
