# groups: at most |A| worlds, deterministic and randomised; three actions reached; own code
import sys; sys.path.insert(0,sys.argv[1]); from rv import *
from scipy.optimize import linprog
r=np.random.default_rng(5)
def det(C): return C.max(0).min()
def mix(C): m,s=C.shape; return linprog(np.r_[np.zeros(s),1],A_ub=np.c_[C,-np.ones(m)],b_ub=np.zeros(m),A_eq=[np.r_[np.ones(s),0]],b_eq=[1],bounds=[(0,None)]*(s+1)).fun
w=[0,0];pf=[0,0];N=300
for _ in range(N):
    k=r.integers(2,5);m=7;C=r.random((m,k))
    for z,f in enumerate((det,mix)):
        j=f(C);g=max(f(C[list(c)]) for c in itertools.combinations(range(m),k));w[z]=max(w[z],j-g)
        if k==2: pf[z]=max(pf[z],j-max(f(C[list(c)]) for c in itertools.combinations(range(m),2)))
print('joint minus best group of |A| worlds, fixed %.1e, random %.1e; two actions, pairs: %.1e %.1e'%(*w,*pf))
for k in (2,3,4,5): C=np.eye(k); print(k,'actions, world i excludes action i: joint',det(C),'largest group of k-1',max(det(C[list(c)]) for c in itertools.combinations(range(k),k-1)))
# randomised insertion with own code incl. zero weights and ties, and pair weights deterministic vs randomised
mx=0;lower=0
for _ in range(600):
    n=r.integers(2,6);m=r.integers(3,7);l=r.exponential(size=n)*(r.random(n)<.7);X=np.sort(r.integers(0,5,(m,n)) if r.random()<.5 else 4*r.random((m,n)),1)/4;C=costs(X,l,r.random());p=max(mix(C[[a,b]]) for a in range(m) for b in range(a+1,m));q=max(det(C[[a,b]]) for a in range(m) for b in range(a+1,m));mx=max(mx,abs(mix(C)-max(p,0)));lower+=p<q-1e-9
print('random slot, zero weights and ties allowed: largest |joint-pair| %.1e; pair weight falls in %.0f%% of sets'%(mx,lower/6))
