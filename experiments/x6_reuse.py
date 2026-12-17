"""X6 reuse: does a remembered block pattern (undo and shifts, no symbols) cut the tries to the true account on a new table?
python -m experiments.x6_reuse OUT SEED [SEED ...]"""
import ctypes, json, subprocess, sys, tempfile, time
from pathlib import Path
import numpy as np
from experiments import x6_switch as W

_so = Path(tempfile.mkdtemp())/'x6_reuse.dylib'


def lib():
    subprocess.run(['cc', '-O2', '-shared', '-o', str(_so), str(Path(__file__).with_suffix('.c'))], check=True); L = ctypes.CDLL(str(_so)); P = ctypes.c_void_p
    L.search_mem.argtypes = [ctypes.c_int, P, P, P, ctypes.c_uint64, ctypes.c_int, ctypes.c_int, P, ctypes.c_int, ctypes.c_double, P, P]; L.search_mem.restype = ctypes.c_double
    L.account.argtypes = [ctypes.c_int, P, P, P, P, P]; L.account.restype = ctypes.c_double; return L


def entries(name, s):
    T, o, g, truth = W.make(name, s); fit = np.arange(307, 921); x, y, z = (v[fit].astype(np.int32).copy() for v in (W.gx[g], W.gy[g], o)); return T, o, g, truth, x, y, z


def solve(L, name, s, pat=None, mode=0, rs=0):
    """mode 0: no memory; 1: pattern as remembered; 2: shifts re-aligned at random each memory start (for a composed pattern)"""
    T, o, g, truth, x, y, z = entries(name, s); ptr = lambda v: v.ctypes.data; j = np.zeros(2); target = L.account(len(x), ptr(x), ptr(y), ptr(z), ptr(truth), ptr(j)) if truth is not None else -1.
    p = np.zeros(8, np.int32) if pat is None else np.asarray(pat, np.int32); out = np.zeros(152, np.int32); info = np.zeros(5); t0 = time.process_time()
    bits = L.search_mem(len(x), ptr(x), ptr(y), ptr(z), s+rs, W.STARTS, W.KICKS, ptr(p), mode, target, ptr(out), ptr(info)); f, r, c, op, sh = W.unpack(out)
    Wt = W.apply(out); sole = np.bincount(f, minlength=48)[f] == 1; un = np.ones(48*48, bool); un[g] = False
    return dict(table=name, seed=s, mode=mode, pattern=p.tolist(), bits=bits, target=target, solved=bool(target > 0 and bits <= target+1e-6), tries=int(info[3]), memory_starts=int(info[4]), unseen=float(((f[T] == Wt) & sole[T]).ravel()[un].mean()), explained=info[0]/len(x), found=np.concatenate([op.ravel(), sh.ravel()]).tolist(), sec=time.process_time()-t0)


def random_pattern(rng): return np.concatenate([rng.integers(4, size=4), rng.integers(48, size=4)]).tolist()


PAIRS = (('D24', 'switch'), ('D24', 'D24'), ('Z2xZ24', 'Z2xZ24'), ('Dic12', 'Dic12'), ('D24', 'Dic12'), ('Z2xZ24', 'Dic12'), ('Dic12', 'D24'), ('D24', 'clean'), ('Z2xZ24', 'clean'))


def run(L, s, say):
    src = {}
    for name in ('D24', 'Z2xZ24', 'Dic12'): r = solve(L, name, s); src[name] = r; say(dict(r, kind='source'))
    rng = np.random.default_rng(s+77); tgt_seed = s+1000
    for name in sorted({t for _, t in PAIRS}): say(dict(solve(L, name, tgt_seed), kind='none'))
    for a, b in PAIRS:
        if src[a]['solved']: say(dict(solve(L, b, tgt_seed, src[a]['found'], 1), kind='memory', source=a))
    for name in sorted({t for _, t in PAIRS}): say(dict(solve(L, name, tgt_seed, random_pattern(rng), 1), kind='random memory'))
    if src['D24']['solved'] and src['Z2xZ24']['solved']:
        comp = src['D24']['found'][:4]+src['Z2xZ24']['found'][4:]; say(dict(solve(L, 'Dic12', tgt_seed, comp, 2), kind='composed', source='D24 op + Z2xZ24 shift'))


if __name__ == '__main__':
    L = lib(); t0 = time.time()
    with open(sys.argv[1], 'x') as out:
        for s in map(int, sys.argv[2:]): run(L, s, lambda r: print(json.dumps(dict(r, t=round(time.time()-t0))), file=out, flush=True))
