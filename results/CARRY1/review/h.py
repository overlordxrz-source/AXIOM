from own import *; from c import *
import time
for n,K,m in ((5,1,8),(5,1,16),(5,1,20),(6,1,12),(6,1,14),(4,1,20),(4,1,28),(7,1,8)):
    lam=half(n);lf,cnt=avggame(n,K,m,lam);V,Q=solve(n,K,m,{S:a.min(2).sum(1).reshape((m+1,)*K) for S,a in lf.items()});old=Game('ins',lam,K,np.linspace(0,1,m+1));v=float(V[()])
    print(f'n={n} K={K} grid {m+1}: worst-case first {old.first()} average first {[i+1 for i in range(n) if Q[(),i]<=v+1e-9]} by first query {["%.4f"%(float(Q[(),i])/v) for i in range(n)]}',flush=True)
