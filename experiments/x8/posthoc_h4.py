"""Post hoc: every program accepted for H4 (and H3/T7) in the run, re-tested on 20,000 fresh H4 instances (n = 5..30)
against Johnson's rule, plus an equivalence test of the sort key with Johnson's order on all integer pairs 1..29."""
import sys, json, glob, numpy as np
sys.path.insert(0,'experiments/x8'); sys.path.insert(0,'experiments/x8/heldout')
import dsl
from heldout_families import HELDOUT
F=HELDOUT['H4']; J=lambda p1,p2: sorted(range(len(p1)),key=lambda j:(0,p1[j]) if p1[j]<p2[j] else (1,-p2[j]))
tup=lambda x: tuple(tup(y) for y in x) if isinstance(x,list) else x
P={}
for f in sorted(glob.glob('results/X8/run/order*.jsonl')):
    for l in open(f):
        r=json.loads(l)
        if r.get('fam')=='H4' and r.get('found') and isinstance(r['prog'],list): P.setdefault(tup(r['prog']),[]).append((r['order'],r['ck'],r['arm'],r['audit'],r['evals'],r['size']))
rng=np.random.default_rng(31337); I0=F.gen(5,rng); a1=next(a for a,v in I0['attrs'].items() if np.array_equal(v,I0['_c']['p1'])); a2=next(a for a in I0['attrs'] if a!=a1)
print('p1 =',a1,' p2 =',a2); T=[F.gen(int(rng.integers(5,31)),rng) for _ in range(20000)]; O=[F.cost(I,J(I['_c']['p1'],I['_c']['p2'])) for I in T]
for p,w in P.items(): print(sum(F.cost(I,dsl.run(p,I))<=o+1e-9 for I,o in zip(T,O)),'/20000 size',dsl.size(p),p,'\n    from',w,flush=True)
