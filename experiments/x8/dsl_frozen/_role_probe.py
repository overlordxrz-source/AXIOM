# Design-time helper: decide which attribute name plays which role by scoring candidate rules (F.cost vs F.milp).
# Uses only inst['attrs'] inside the programs; F.cost / F.milp are used only as the external scorer.
import itertools, numpy as np
from train_families import FAMILIES
from dsl import run, A
def templ(fid, x, y):
    if fid == 'T2': return ('argsort', ('div', A(x), A(y)))
    if fid == 'T3': return ('argsort', A(x))
    if fid == 'T5': return ('gpack', ('argsort', A(y)), ('mul', ('le', A(x), ('col', A(x))), ('lt', ('col', A(x)), A(y))), 1)
    if fid == 'T7': return ('gpack', ('argsort', ('sub', 0, A(y))), ('le', A(x), ('col', A(x))), A(x))
for fid in ('T2', 'T3', 'T5', 'T7'):
    F = FAMILIES[fid]; insts = [F.gen(7, np.random.default_rng(s)) for s in range(6)]
    names = list(insts[0]['attrs'])
    for x, y in itertools.permutations(names, 2):
        ok = 0
        for I in insts:
            o = F.milp(I, 30)['obj']; ok += abs(F.cost(I, run(templ(fid, x, y), I)) - o) <= 1e-6
        print(fid, 'roles (x,y)=', (x, y), 'matches', ok, '/', len(insts))
