from own import *; from c import *; import time
print('--- average yardstick, finer grids / other sizes')
for n,K,m in ((5,3,10),(5,3,12),(5,3,14),(5,3,16),(5,4,8),(5,4,10),(5,1,12),(6,3,8),(6,2,10)):
    t0=time.time();lam=half(n);lf,cnt=avggame(n,K,m,lam)
    V,Q=solve(n,K,m,{S:a.min(2).sum(1).reshape((m+1,)*K) for S,a in lf.items()});old=Game('ins',lam,K,np.linspace(0,1,m+1));v=float(V[()])
    print(f'n={n} K={K} grid {m+1}: worst-case first {old.first()} average first {[i+1 for i in range(n) if Q[(),i]<=v+1e-9]} by first query {["%.4f"%(float(Q[(),i])/v) for i in range(n)]} {time.time()-t0:.1f}s',flush=True)
# known thresholds in the average: exclude the artefact of threshold set: 3 thresholds only
for thr in ([.13,.37,.71],[.5+1e-3]):
    n,K,m=5,3,12;lf,cnt=avggame(n,K,m,half(n),thr);V,Q=solve(n,K,m,{S:a.min(2).sum(1).reshape((m+1,)*K) for S,a in lf.items()});v=float(V[()]);print(' thresholds',thr,'first by average',["%.4f"%(float(Q[(),i])/v) for i in range(n)])
