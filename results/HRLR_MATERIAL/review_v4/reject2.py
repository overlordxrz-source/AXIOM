"""Rejecting: rule as written (each arm keeps 9 of 10 of ITS OWN found links) against thresholds at which every arm keeps a true link in 40 of 100 questions."""
import numpy as np
rng=np.random.default_rng(7); N=60000
oth=np.sort(rng.normal(size=(N,149)),1); ten=oth[:,-10]; mx=rng.normal(size=(N,150)).max(1)
def m(mu):
    t=rng.normal(mu,1,N); f=t>ten; a=(mx>np.quantile(t[f],.1)).mean()
    kept=np.where(f,t,-9); thr=np.quantile(kept,.6); b=1. if f.mean()<.4 else (mx>thr).mean(); return f.mean(),a,b
for mu in (1,1.5,1.75,2,2.25,2.5,2.75,3,3.5,4): print(f'mu {mu:4.2f} found {m(mu)[0]:.0%}  wrong acceptances: as written {m(mu)[1]:.0%}, all arms at 40 of 100 kept {m(mu)[2]:.0%}')
