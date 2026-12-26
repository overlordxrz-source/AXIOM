# the spread bound on random weight pairs, worst case, all three pure tasks; plus negative control (budget of new game differs / zero leaf)
from own import *; rng=np.random.default_rng(3);bad=0;tight=0;N=0
for _ in range(150):
    n=int(rng.integers(3,6));K=int(rng.integers(1,n));m=8;g=np.linspace(0,1,m+1);w=rng.random(n)+.02;u=rng.random(n)+.02
    A=Game(rng.choice(['ins','rec','sum','mix']),w,K,g);B=Game(rng.choice(['ins','rec','sum','mix']),u,K,g)
    if min(A.v,B.v)<1e-12: continue
    r=np.concatenate([(B.V[S]/np.where(A.V[S]>0,A.V[S],np.nan))[A.V[S]>0] for S in it.combinations(range(n),K)]);s=r.max()/r.min();c=copy(A,B,np.max);N+=1;bad+=c>s+1e-9;tight=max(tight,c/s)
print('random pairs',N,'bound broken',bad,'closest loss/bound %.3f'%tight)
