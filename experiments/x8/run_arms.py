"""X8 run (protocol: research/preregistrations/X8_RUN.md). usage: run_arms.py ORDER_INDEX OUT.jsonl  (append; one
JSON line per (phase, checkpoint, family, arm)). One process = one curriculum order."""
import sys, json, time, zlib, collections, numpy as np
sys.path.insert(0, 'experiments/x8'); sys.path.insert(0, 'experiments/x8/heldout')
import dsl, engine, arms, specialists, specialists_full
from train_families import FAMILIES
from heldout_families import HELDOUT
MASTER = 20261220; BUDGET = 200_000; MAXSIZE = 10; KINDS = ('norel', 'rel', 'cooc', 'rand')
oi = int(sys.argv[1]); out = open(sys.argv[2], 'a'); sub = len(sys.argv) > 3  # any 3rd argument: smoke test, training only
order = [list(FAMILIES)[i] for i in np.random.default_rng([MASTER, oi]).permutation(7)]
def emit(**k): out.write(json.dumps(dict(order=oi, **k), default=str) + '\n'); out.flush()
emit(phase='order', curriculum=order)
libs = {k: arms.Library(k, seed=oi) for k in KINDS}; snaps = {0: {}}
rfr = []; rrng = np.random.default_rng([MASTER, oi, 1])     # random library: one random schema per norel fragment
solved = {}; sources = {}                                    # fid -> program; fid -> (signature, features)
seen_src = {}                                                # R-feat: all training families met so far (S-train rule names)
SRULE = dict(T1='sort', T2='ratio', T3='sort', T4='line', T5='interval', T6='rr', T7='greedy_add')
AUD = {}
def audit(F, fid, prog, rng):
    """Not seen by any arm: exactness of an accepted program on 300 fresh larger instances against the textbook optimum."""
    if (fid, prog) in AUD: return AUD[fid, prog]
    ok = tot = 0
    for _ in range(40 if fid == 'H5' else 300):   # H5: exact DP is exponential
        I = F.gen(int(rng.integers(8, 10 if fid == 'H5' else 16)), rng)
        best = min(F.cost(I, specialists_full.run_full(c, I, F.cost)) for c in specialists_full.candidates_full(I, F.cost) if fid == 'H5' or c[0] != 'tard_dp')   # tard_dp: only H5 needs it, 2^n
        try: v = F.cost(I, dsl.run(prog, I))
        except Exception: v = float('inf')
        tot += 1; ok += v <= best + 1e-6
    AUD[fid, prog] = f'{ok}/{tot}'; return AUD[fid, prog]
def run_family(F, fid, phase, ck, libs, rfr, solved, sources, met, task=None):
    if task is None: task = arms.Task(F, fid, np.random.default_rng([MASTER, oi, 2, zlib.crc32(fid.encode())]))
    I = task.val[0]; res = {}; t = time.perf_counter()
    def rec(arm, r, **k):
        nonlocal t
        res[arm] = r; a = audit(F, fid, r.get('prog'), np.random.default_rng([MASTER, oi, 3])) if isinstance(r.get('prog'), tuple) else None
        emit(phase=phase, ck=ck, fam=fid, arm=arm, audit=a, wall=round(time.perf_counter() - t, 2), **{q: v for q, v in r.items()}, **k); t = time.perf_counter()
    if F.sol_type in dsl.SOL_TYPE:
        if 'plain' not in task.__dict__: task.plain = arms.search(task, (), 'plain', None, MAXSIZE, BUDGET)
        rec('plain', task.plain)
        for k in KINDS:
            L = libs[k]; b = L.bound(I); rec('L-' + k, arms.search(task, b, k, L.scorer(), MAXSIZE, BUDGET), leaves=len(b), frags=len(L.frags), maint=L.maint)
        b = tuple(dict.fromkeys(q for e in rfr for q in engine.instantiate(e, I))); rec('L-random', arms.search(task, b, 'random', None, MAXSIZE, BUDGET), leaves=len(b), frags=len(rfr))
        near = arms.rank_sources(task, {k: v for k, v in sources.items() if k in solved}); sig = arms.signature(I)
        rec('NN', arms.reuse(task, [solved[k] for k in near[:1]], True), src=near[:1])
        rec('L-flat', arms.reuse(task, [solved[k] for k in near], True), src=near)
        rec('cache', arms.reuse(task, [solved[k] for k in near if sources[k][0] == sig], False), src=[k for k in near if sources[k][0] == sig])
    C = specialists.candidates(I, F.cost); rec('S-train', arms.specialist(task, C, specialists.run))
    nf = arms.rank_sources(task, met)[:1]
    rec('R-feat', arms.specialist(task, [c for c in C if nf and c[0] == SRULE[nf[0]]], specialists.run), src=nf)
    rec('S-full', arms.specialist(task, specialists_full.candidates_full(I, F.cost), specialists_full.run_full))
    return task, res
def frozen(): return dict(libs={k: L.snapshot() for k, L in libs.items()}, rfr=list(rfr), solved=dict(solved), sources=dict(sources), met=dict(seen_src))
for pos, fid in enumerate(order):
    F = FAMILIES[fid]; task, res = run_family(F, fid, 'train', pos, libs, rfr, solved, sources, seen_src)
    n0 = len(libs['norel'].frags)
    for k in KINDS:
        if res['L-' + k]['found']: libs[k].add(res['L-' + k]['prog'])
    for e in libs['norel'].frags[n0:]: rfr.append(arms.random_schema(e, rrng))
    sg = (arms.signature(task.val[0]), arms.features(task.val)); seen_src[fid] = sg; sources[fid] = sg
    if res['plain']['found']: solved[fid] = res['plain']['prog']
    if pos + 1 in (4, 7): snaps[pos + 1] = frozen()
    if sub and pos + 1 == int(sys.argv[3]): sys.exit(0)
for fid, F in HELDOUT.items():
    task = None
    for ck in (4, 7):
        s = snaps[ck]; task, _ = run_family(F, fid, 'held', ck, s['libs'], s['rfr'], s['solved'], s['sources'], s['met'], task)
emit(phase='done')
