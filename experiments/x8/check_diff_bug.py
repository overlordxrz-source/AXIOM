"""Own check of the reviewer's finding: how many fragment pairs does arms.diff call 'one edit'? And the H1 rounding claim."""
import sys, json, numpy as np
sys.path.insert(0,'experiments/x8'); sys.path.insert(0,'experiments/x8/heldout')
import arms, dsl, zlib, specialists_full
from heldout_families import HELDOUT
L=arms.Library('rel')
for f in ('T1','T2','T3','T4','T6'): L.add(dsl.REFERENCE[f])
n=len(L.frags); p=[(i,j) for i in range(n) for j in range(n) if i!=j]; print('fragments',n,'pairs linked',sum(arms.diff(L.frags[i][0],L.frags[j][0])==1 for i,j in p),'of',len(p),'| different root operator',sum(L.frags[i][0][0]!=L.frags[j][0][0] for i,j in p))
F=HELDOUT['H1']; rng=np.random.default_rng([20261220,0,2,zlib.crc32(b'H1')]); I=[F.gen(7,rng) for _ in range(5)]; o=[F.milp(i,60)['obj'] for i in I]; c=[x for x in specialists_full.candidates_full(I[0],F.cost)]
print('H1 ratio rule passes (rounded, unrounded optimum) per candidate:',[(sum(F.cost(i,specialists_full.run_full(q,i,F.cost))<=round(v)+1e-6 for i,v in zip(I,o)),sum(F.cost(i,specialists_full.run_full(q,i,F.cost))<=v+1e-6 for i,v in zip(I,o))) for q in c],'of 5')
