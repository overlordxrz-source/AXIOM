"""X8 expressibility gate + disguised-copy check on the FROZEN DSL (count before build; run before any arm code exists).
Forecasts (written before running): H1 inexpressible by type (.99); H2 no exact program <= size 6 (.95); H3 expressible
as T7's packing program with weights p (.85) and solved by a training rule after renaming (.8); H4 Johnson expressible
at size ~19 (.85) but no exact program <= size 6 (.85); H5 some program <= 6 passes all 5 validation instances by
luck (.4), near (<= 5%) (.8); H6 no exact program <= 6 (.9), near (.3). Stop: if H4 is inexpressible, frozen X8 has no
genuinely new held-out family.
Validation: 5 instances at n = 7 (proven MILP optima). Test: 30 instances at n = 8..10 (MILP, 60 s)."""
import sys, json, itertools, numpy as np
sys.path.insert(0, 'experiments/x8'); sys.path.insert(0, 'experiments/x8/heldout')
import dsl, engine, specialists
from train_families import FAMILIES
from heldout_families import HELDOUT
rng = np.random.default_rng(20261219)
def role(I, key): return next(k for k, v in I['attrs'].items() if np.array_equal(np.asarray(v), np.asarray(I['_c'][key])))
def A(I, key): return ('attr', role(I, key))
def hand(fid, I):
    if fid == 'H3':   # T7's packing with weights p: rows k: sum_{i in S, d_i <= d_k} p_i <= d_k ; shortest first
        p, d = A(I, 'p'), A(I, 'd'); return ('gpack', ('argsort', p), ('mul', ('le', d, ('col', d)), p), d)
    if fid == 'H4':   # Johnson: key = -1/p1 on {p1 < p2}, +1/p2 elsewhere; ascending
        p1, p2 = A(I, 'p1'), A(I, 'p2'); L = ('lt', p1, p2)
        return ('argsort', ('sub', ('mul', ('sub', 1, L), ('div', 1, p2)), ('mul', L, ('div', 1, p1))))
    return None
def gap(F, I, sol, o):
    v = F.cost(I, sol); return (v - o) / max(abs(o), 1e-9)
out = {}
for fid, F in HELDOUT.items():
    val = [F.gen(7, rng) for _ in range(5)]; vopt = [F.milp(I, 60)['obj'] for I in val]
    test = [F.gen(int(n), rng) for n in rng.integers(8, 11, 30)]; tres = [F.milp(I, 60) for I in test]
    rec = dict(sol_type=F.sol_type, in_DSL_types=F.sol_type in dsl.SOL_TYPE, test_proven=sum(r['proven'] for r in tres))
    if F.sol_type in dsl.SOL_TYPE:
        # (a) plain enumeration up to size 6: exact / near on validation, then re-check survivors on test
        ex = near = 0; ex_test = []; cnt = 0
        for p in dsl.enumerate_programs(val[0], 6):
            cnt += 1
            ok, _, worst = engine.evaluate_candidate(p, F, val, vopt, 0.05)
            if not ok: continue
            near += 1
            if worst <= 1e-9:
                ex += 1
                g = []
                for I, r in zip(test, tres):
                    try:
                        q = engine.instantiate(engine.abstract(p), I)[0] if False else p
                        g.append(gap(F, I, dsl.run(p, I), r['obj']))
                    except Exception: g.append(float('inf'))
                ex_test.append(dict(prog=str(p), test_exact=sum(x <= 1e-9 for x in g), test_max_gap=max(g)))
        rec.update(programs_le6=cnt, exact_on_val=ex, near5_on_val=near, exact_survivors_on_test=ex_test[:5],
                   n_exact_that_stay_exact_on_test=sum(e['test_exact'] == 30 for e in ex_test))
        # (b) hand-written textbook program
        h = hand(fid, val[0])
        if h is not None:
            g = [gap(F, I, dsl.run(hand(fid, I), I), r['obj']) for I, r in zip(val + test, vopt and [dict(obj=o) for o in vopt] + tres)]
            rec.update(hand_size=dsl.size(h), hand_exact=f'{sum(x <= 1e-9 for x in g)}/{len(g)}', hand_max_gap=max(g))
        # (c) disguised-copy: every training REFERENCE program and every S-train specialist, all attribute renamings
        hits = []
        for tid, prog in dsl.REFERENCE.items():
            for q in engine.instantiate(engine.abstract(prog), val[0]):
                ok, _, _ = engine.evaluate_candidate(q, F, val, vopt, 0.0)
                if ok: hits.append(('DSL ' + tid, str(q)))
        acc, tries, _ = specialists.recognise(F, val, vopt, 0.0)
        if acc is not None: hits.append(('S-train', str(acc)))
        rec['training_rules_solving_validation'] = hits
    out[fid] = rec; print(fid, json.dumps(rec, default=str), flush=True)
