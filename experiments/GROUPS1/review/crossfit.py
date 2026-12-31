"""Exploratory, after the test: does more training data help? Five parts of ALL files; train on four (labels of unseen files used!), choose for the registered starts in the fifth."""
import sys; sys.argv=["x","none"]
from learned2 import *
allf=np.unique(w.mod); part=np.random.default_rng(21).permutation(len(allf))%5; A=starts(w); M=w.mod[A]; full=lambda a: np.ones(W,bool); out={}
for h in range(5):
    R=data(allf[part!=h],2500); q=np.flatnonzero(np.isin(M,allf[part==h]))
    for kd,ep in (("linear",4),("net",4),("net",15)):
        v=out.setdefault(f"{kd} {ep}",np.zeros(len(A))); v[q]=[w.overlap(g) for g in roll2(A[q],full,fit2(R,kd,ep,1))]; print(h,kd,ep,v[q].mean().round(3),flush=True)
V={"file order":[w.overlap(w.order(a,T)) for a in A],"all-knowing":[w.overlap(w.oracle(a,T)) for a in A],"grown":[w.overlap(w.grown(a,T)) for a in A],**out}; V={k:np.array(v) for k,v in V.items()}; table(w,A,V); ro=V["all-knowing"]-V["file order"]
for k in out: print(k,"minus grown in shares",f(boot(M,V[k]-V["grown"],ro)))
