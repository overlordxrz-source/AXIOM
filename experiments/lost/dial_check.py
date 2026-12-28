import numpy as np
r=np.random.default_rng(3); bad=0; tight=[]
for k in range(3000):
    n=r.integers(2,7); m=r.integers(1,6); w=r.dirichlet(np.ones(m)); p=r.dirichlet(np.ones(n)*r.choice([.3,1,5]),m); q=r.dirichlet(np.ones(n)*r.choice([.3,1,5]),m)  # q: true chances
    F=p.argmax(1); G=r.integers(0,n,m); d=G!=F
    if not d.any(): continue
    pg=p[np.arange(m),G]; qg=q[np.arange(m),G]; D=(w*d).sum(); E=(w*d*(qg-pg)).sum(); L=np.r_[4*E/D,np.linspace(-12,12,481)][:,None]
    eps=-(w*d*(np.log(1-pg+pg*np.exp(L))-L*qg)).sum(1).min(); bad+=eps<2*E*E/D-1e-9; tight.append(2*E*E/D/max(eps,1e-12))
print("cases",len(tight),"broken",bad,"tightest",max(tight))
