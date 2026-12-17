"""X6 switch: find position map, hidden groups and per-block use of undo and shifts. python -m experiments.x6_switch OUT SHARD | practice"""
import ctypes, json, subprocess, sys, tempfile, time
from pathlib import Path
import numpy as np
from experiments import x2_groups as G, x2_run as X
from experiments.x6_count import typo
N = 48; I = np.arange(N); gx, gy = np.divmod(np.arange(N*N), N); SA, SB = np.array([1, 1, -1, -1]), np.array([1, -1, 1, -1]); EVEN = I % 2
_so = Path(tempfile.gettempdir())/'x6_switch_run.dylib'


def lib():
    subprocess.run(['cc', '-O2', '-shared', '-o', str(_so), str(Path(__file__).with_suffix('.c'))], check=True); L = ctypes.CDLL(str(_so)); P = ctypes.c_void_p
    L.search.argtypes = [ctypes.c_int, P, P, P, ctypes.c_uint64, ctypes.c_int, ctypes.c_int, P, P]; L.search.restype = ctypes.c_double; L.account.argtypes = [ctypes.c_int, P, P, P, P, P]; L.account.restype = ctypes.c_double; return L


def state(f, r, c, op, sh): return np.concatenate([np.ravel(v) for v in (f, r, c, op, sh)]).astype(np.int32)
def unpack(s): return s[:48], s[48:96], s[96:144], s[144:148].reshape(2, 2), s[148:152].reshape(2, 2)


def apply(s):
    """the table of positions the account predicts"""
    f, r, c, op, sh = unpack(s); o = op[r[:, None], c[None]]; return (SA[o]*f[:, None]+SB[o]*f[None]+sh[r[:, None], c[None]]) % N


TRUE = dict(clean=([0]*48, [0]*48, [[0, 0], [0, 0]], [[0, 0], [0, 0]]), D24=(EVEN, [0]*48, [[0, 0], [1, 1]], [[0, 0], [0, 0]]), Z2xZ24=(EVEN, EVEN, [[0, 0], [0, 0]], [[0, 0], [0, 46]]), Dic12=(EVEN, EVEN, [[0, 0], [1, 1]], [[0, 0], [0, 24]]))


def make(name, s):
    r = np.random.default_rng(s); k, _, a = name.partition(':'); truth = None
    if k == 'switch': truth = state(I, np.isin(I, r.permutation(N)[:24]), [0]*48, [[0, 0], [1, 1]], [[0, 0], [0, 0]])
    elif k in TRUE: truth = state(I, *TRUE[k])
    if truth is not None: raw = apply(truth)
    else:
        raw = np.add.outer(I, I) % N
        if k == 'region': i = np.ix_(r.permutation(N)[:24], r.permutation(N)[:24]); raw[i] = X.isotope(raw.copy(), r, False)[i]
        if k == 'scattered': raw = typo(raw.ravel(), .25, r).reshape(N, N)
        if k == 'isotope': raw = X.isotope(raw, r, False)
        if k == 'random': raw = r.integers(N, size=(N, N))
    p = r.permutation(N); T = np.empty((N, N), int); T[np.ix_(p, p)] = p[raw]; g = r.permutation(N*N)[:921]; o = T.ravel()[g].copy()
    if truth is not None: q = np.argsort(p); f, rr, c, op, sh = unpack(truth); truth = state(f[q], rr[q], c[q], op, sh); assert (f[q][T] == apply(truth)).all()
    return T, typo(o, float(a), r) if a else o, g, truth


def selftest():
    """the four named tables really are the groups they are named after, or the claim 'composition' is empty"""
    def group(t): e = [i for i in I if (t[i] == I).all()]; return len(e) == 1 and all((t[t[a]] == t[a][t]).all() for a in I)
    Q = {}
    for k in TRUE: t = apply(state(I, *TRUE[k])); assert group(t), k; Q[k] = sorted(order(t, i) for i in I), bool((t == t.T).all())
    for k, raw in (('D24', X.dihedral(24)), ('Z2xZ24', G.product(2, 24)), ('clean', G.cyclic(48))): assert Q[k] == (sorted(order(raw, i) for i in I), bool((raw == raw.T).all())), k
    assert Q['Dic12'][0].count(2) == 1 and not Q['Dic12'][1] and Q['D24'][0].count(2) == 25       # one element of order 2 and non-commuting: dicyclic
    return 'composition self-test passed'


def order(t, i):
    e = [k for k in I if (t[k] == I).all()][0]; k, v = 1, i
    while v != e: v = t[v, i]; k += 1
    return k


def one(L, name, s, starts, kicks):
    T, o, g, truth = make(name, s); fit, val = np.arange(307, 921), np.arange(307); x, y, z = (v[fit].astype(np.int32).copy() for v in (gx[g], gy[g], o)); out = np.zeros(152, np.int32); info = np.zeros(3); t0 = time.process_time(); ptr = lambda v: v.ctypes.data
    bits = L.search(len(x), ptr(x), ptr(y), ptr(z), s, starts, kicks, ptr(out), ptr(info)); sec = time.process_time()-t0; f, r, c, op, sh = unpack(out); W = apply(out); sole = np.bincount(f, minlength=N)[f] == 1; right = (f[T] == W) & sole[T]; un = np.ones(N*N, bool); un[g] = False
    res = dict(table=name, seed=s, bits=bits, explained=info[0]/len(x), extra_bits=info[1], found_at=int(info[2]), val=float(((f[o[val]] == W[gx[g[val]], gy[g[val]]]) & sole[o[val]]).mean()), unseen=float(right.ravel()[un].mean()), op=op.tolist(), shift=sh.tolist(), rows=int(r.sum()), cols=int(c.sum()), sec=sec, state=out.tolist())
    if truth is not None:
        j = np.zeros(2); res['true_bits'] = L.account(len(x), ptr(x), ptr(y), ptr(z), ptr(truth), ptr(j)); res['true_explained'] = j[0]/len(x); tr = unpack(truth)[1]; a = float((tr == r).mean()); res['rows_match'] = max(a, 1-a)
    return res


TABLES = ('clean', 'D24', 'Z2xZ24', 'Dic12', 'switch', 'D24:.1', 'region', 'scattered', 'isotope', 'random'); STARTS, KICKS = 40000, 4000
if __name__ == '__main__':
    print(selftest(), flush=True); L = lib()
    if sys.argv[1] == 'practice':
        for t in TABLES:
            for s in (6690, 6691, 6692): r = one(L, t, s, STARTS, KICKS); print(t, s, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k not in ('table', 'seed', 'state')}, flush=True)
    else:
        with open(sys.argv[1], 'x') as out:
            for t in TABLES:
                for s in range(6700+int(sys.argv[2]), 6710, 2): print(json.dumps(one(L, t, s, STARTS, KICKS)), file=out, flush=True)
