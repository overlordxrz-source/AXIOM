"""Is D24 (rejected in X5 as false) exactly the adder plus `undo`, switched by which row group x is in? Exact integers. Positions: turn a (0..23), flip e -> 2a+e on the wheel of 48."""
import numpy as np
from experiments import x2_groups as G, x2_run as X
N=48; I=np.arange(N); D=X.dihedral(24); Z=G.product(2,24)
assert all((D[D[a]]==D[a][D]).all() for a in I) and (D!=D.T).any()                     # a non-commuting group, every triple checked
out=[]
for name,pos in (('raw = a + 24e',2*(I%24)+I//24),('raw = 2a + e',I)):
    f=pos; sw=np.where((f%2==0)[:,None],f[:,None]+f[None],f[:,None]-f[None])%N; out.append((name,float((sw==f[D]).mean())))
print('D24 as x+y when x is even, x-y when x is odd, share of 2304 entries right:',out)
f=2*(I%24)+I//24; o=f%2
print('one part only: x+y',((f[:,None]+f)%N==f[D]).mean(),' x-y',((f[:,None]-f)%N==f[D]).mean())
print('Z2xZ24 as x+y, minus 2 when both are odd:',((f[:,None]+f-2*(o[:,None]*o))%N==f[Z]).mean(),' x+y alone',((f[:,None]+f)%N==f[Z]).mean())
r=np.random.default_rng(0); p=r.permutation(2)[o]; print('negative control, switch set at random rows:',((np.where((r.permutation(o)==0)[:,None],f[:,None]+f[None],f[:,None]-f[None])%N)==f[D]).mean())
