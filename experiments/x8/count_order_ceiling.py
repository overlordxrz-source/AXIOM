"""Count before build (X8 addendum 2): how many evaluations can ANY within-level ordering save?
For each training family, plain order: position of the first accepted program within its final size level,
the size of that level, and evals spent on earlier levels (which no within-level ordering can remove).
Ceiling saving = evals spent on the final level before the accepted program (the accepted program itself costs len(val) evals)."""
import sys, numpy as np, collections
sys.path.insert(0, 'experiments/x8')
from train_families import FAMILIES
import engine, dsl
rng = np.random.default_rng(31)
for name in ('T1', 'T2', 'T3', 'T4', 'T6'):
    F = FAMILIES[name]; val = [F.gen(7, rng) for _ in range(5)]; opt = [F.milp(I, 60)['obj'] for I in val]
    r = engine.discover(F, val, opt, max_size=6); s = dsl.size(r['prog'])
    per = collections.Counter(dsl.size(p) for p in dsl.enumerate_programs(val[0], s))
    before = sum(c for k, c in per.items() if k < s); pos = r['candidates'] - before
    # evals on earlier levels (each rejected candidate costs >= 1 eval; recompute exactly)
    ev_before = 0
    for p in dsl.enumerate_programs(val[0], s - 1):
        ok, u, _ = engine.evaluate_candidate(p, F, val, opt, 0.0); ev_before += u
    print(dict(fam=name, prog=str(r['prog']), size=s, total_evals=r['evals'], level_sizes=dict(sorted(per.items())),
               cands_before_level=before, position_in_level=pos, level_size=per[s],
               evals_on_earlier_levels=ev_before, accepted_prog_evals=len(val), max_saving_evals=r['evals'] - ev_before - len(val)), flush=True)
