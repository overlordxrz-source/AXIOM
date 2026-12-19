"""Count before build: can ANY library arm reach the held-out targets? Generous libraries (upper bounds on every
registered library arm, since L-rel / L-norel / L-cooc / L-rand share one reachable set and L-flat / random are smaller):
  G1 = schemas of every subterm (size >= 2) of every training program found by plain search (max size 7);
  G2 = G1 + schemas of the REFERENCE programs of T5 and T7 (as if they had been found: a 'told' upper bound).
For H3 and H4: discovery with schemas re-bound to the family's attributes, max size 7, budget 300k evals, tol 0,
validation 8 instances (n = 7); any program found is re-checked on 30 test instances."""
import sys, numpy as np, time
sys.path.insert(0, 'experiments/x8'); sys.path.insert(0, 'experiments/x8/heldout')
import dsl, engine
from train_families import FAMILIES
from heldout_families import HELDOUT
rng = np.random.default_rng(4242)
found = {}
for tid in sorted(FAMILIES):
    F = FAMILIES[tid]; val = [F.gen(7, rng) for _ in range(5)]; opt = [F.milp(I, 60)['obj'] for I in val]
    r = engine.discover(F, val, opt, max_size=7, budget=200_000)
    found[tid] = r['prog']; print(tid, 'plain search:', 'found ' + str(r['prog']) if r['found'] else 'NOT found', 'evals', r['evals'], flush=True)
G1 = []
for p in found.values():
    if p is not None:
        for e in engine.schemas_of(p):
            if e not in G1: G1.append(e)
G2 = list(G1)
for tid in ('T5', 'T7'):
    for e in engine.schemas_of(dsl.REFERENCE[tid]):
        if e not in G2: G2.append(e)
print('library sizes: G1', len(G1), 'G2', len(G2), flush=True)
for fid in ('H3', 'H4'):
    F = HELDOUT[fid]; val = [F.gen(7, rng) for _ in range(8)]; opt = [F.milp(I, 60)['obj'] for I in val]
    test = [F.gen(int(n), rng) for n in rng.integers(8, 11, 30)]; topt = [F.milp(I, 60)['obj'] for I in test]
    for name, G in (('none', []), ('G1', G1), ('G2', G2)):
        lib = [q for e in G for q in engine.instantiate(e, val[0])]
        t = time.perf_counter(); r = engine.discover(F, val, opt, library=lib, max_size=7, budget=300_000)
        msg = f'{fid} library {name} ({len(lib)} bound fragments): found {r["found"]} evals {r["evals"]} candidates {r["candidates"]} size reached {r["size_reached"]} [{time.perf_counter()-t:.0f}s]'
        if r['found']:
            ex = sum(F.cost(I, dsl.run(r['prog'], I)) <= o + 1e-9 for I, o in zip(test, topt)); msg += f' prog {r["prog"]} test exact {ex}/30'
        print(msg, flush=True)
