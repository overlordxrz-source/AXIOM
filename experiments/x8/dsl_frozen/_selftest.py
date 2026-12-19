# Self-tests of the dsl.py API (typeof, run, size, subterms, expand, enumerate_programs with a library).
import numpy as np, dsl
from train_families import FAMILIES
errs = 0
def check(cond, msg):
    global errs
    print(('PASS ' if cond else 'FAIL ') + msg)
    errs += (not cond)
insts = {fid: F.gen(7, np.random.default_rng(5)) for fid, F in FAMILIES.items()}
for fid, p in dsl.REFERENCE.items():
    I = insts[fid]
    check(dsl.typeof(p, I) == dsl.SOL_TYPE[I['sol_type']], f'{fid} reference type')
    st_inst = dsl.subterms(p, I); st_free = dsl.subterms(p)
    check([t for _, t in st_inst] == [t for _, t in st_free], f'{fid} subterm types inferred without inst = with inst')
    check(len(st_inst) == dsl.size(p), f'{fid} #subterms == size')
    sol = dsl.run(p, I)
    check(np.isfinite(FAMILIES[fid].cost(I, sol)), f'{fid} reference feasible')
# T5 with its packing matrix as a library leaf: should be found at size 5, and the enumerator must be size-monotone
I = insts['T5']; M = dsl.REFERENCE['T5'][2]
progs = list(dsl.enumerate_programs(I, 5, library=[M]))
sizes = [dsl.size(q) for q in progs]
check(sizes == sorted(sizes), 'enumeration in nondecreasing size')
hit = [q for q in progs if dsl.expand(q) == dsl.REFERENCE['T5']]
check(len(hit) == 1 and dsl.size(hit[0]) == 5, f'T5 reference found at size 5 with library leaf: {hit}')
check(all(dsl.typeof(q, I) == 'Subset' for q in progs), 'all enumerated programs are Subset-typed')
# fragment naming attributes of another family is skipped (no error)
progs2 = list(dsl.enumerate_programs(I, 3, library=[dsl.REFERENCE['T2'][1]]))
check(all('lib' not in repr(q) for q in progs2), 'foreign fragment skipped')
# a library fragment of the solution type is itself a size-1 program
progs3 = list(dsl.enumerate_programs(I, 1, library=[dsl.REFERENCE['T5']]))
check(progs3 == [('lib', dsl.REFERENCE['T5'])], 'solution-typed fragment is a size-1 program')
# ill-typed programs raise
for bad in [('argsort', ('col', ('attr', 'nrib'))), ('gpack', ('argsort', ('attr', 'nrib')), ('attr', 'nrib'), 1),
            ('argsort', ('attr', 'zzzz'))]:
    try: dsl.typeof(bad, I); check(False, f'ill-typed accepted: {bad}')
    except TypeError: check(True, f'ill-typed rejected: {bad}')
try: dsl.run(('argsort', ('attr', 'nrib')), I); check(False, 'wrong output type accepted')
except TypeError: check(True, 'run rejects a Perm program on a subset instance')
try: dsl.run(('argsort', ('row', ('attr', 'igme'), 99)), insts['T4']); check(False, 'bad row index accepted')
except IndexError: check(True, 'row index out of range raises')
# every enumerated program up to size 5 either runs or raises a clean exception; no program reads _c
for fid in ('T2', 'T4', 'T6', 'T7'):
    I = dict(insts[fid]); I.pop('_c')   # programs must not need hidden data
    nrun = nraise = 0
    for q in dsl.enumerate_programs(I, 6):
        try: dsl.run(q, I); nrun += 1
        except (IndexError, TypeError, ValueError): nraise += 1
    check(nrun > 0, f'{fid}: {nrun} programs ran without _c, {nraise} raised')
print('ERRORS', errs)
