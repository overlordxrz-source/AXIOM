"""Gate 1 (exploratory, 23 December 2026): do kinds of description invented by people open the leftovers, and at what price? n-gram closed position sets, no memory, every failed try charged. gate1.py control | left | hard FILES"""
import sys, os, subprocess, ctypes, time, collections, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N
S = os.path.join(N.HERE, 'windows.cpp'); O = os.path.join(os.path.dirname(N.LIB), 'windows.dylib')
if not os.path.exists(O) or os.path.getmtime(O) < os.path.getmtime(S): subprocess.run(['c++', '-O2', '-shared', '-fPIC', '-std=c++17', '-o', O + str(os.getpid()), S], check=True); os.replace(O + str(os.getpid()), O)
W = ctypes.CDLL(O); p = lambda a: a.ctypes.data_as(ctypes.c_void_p)
def windows(m, n, h, cap): m = np.ascontiguousarray(m, np.int8); r = np.zeros(len(m), np.int8); c = np.zeros(len(m), np.int64); W.windows_many(p(m), ctypes.c_long(len(m)), m.shape[1] // 2, n, h, cap, p(r), p(c)); return r, c
STEPS = [(1, 0), (2, 0), (3, 0), (4, 0), (2, 1), (5, 0), (6, 0), (3, 1), (2, 2), (8, 0), (4, 1), (3, 2), (10, 0), (6, 1), (4, 2), (2, 4), (12, 0), (3, 4), (8, 1), (6, 2)]
def ladder(H, cap=20000):
    op = np.arange(len(H)); by, cost = np.full(len(H), -1), np.zeros(len(H))
    for j, (n, h) in enumerate(STEPS):
        if len(op): r, c = windows(H[op], n, h, cap); cost[op] += c; by[op[r == 1]] = j; op = op[r != 1]
    return by, cost
if __name__ == '__main__':
    t0 = time.time(); what = sys.argv[1]
    if what == 'control':
        m, k, _ = N.sample(5, 3000, 7, 300000); late = m[k > 25]; by, c = ladder(late, 5000); print('machines that stop, after more than 25 steps:', len(late), 'wrongly proved:', int((by >= 0).sum()))
        z = np.load('scratch/never/count2/count2_5_1.npz'); q = np.where(z['need'] == 2)[0][:1500]; by, c = ladder(z['m'][q]); print('machines with a 2-class automaton proved by windows:', round(float((by >= 0).mean()), 3), 'mean moves', int(c.mean()))
    if what == 'left':
        z = np.load('scratch/never/left7.npz'); H = z['m']; kind = np.array(['needs ' + str(q) if q < 99 else 'none up to 7' if r == 0 else 'budget' for q, r in zip(z['need'], z['res'][:, 0])]); by, c = ladder(H); ok = by >= 0
        print('leftovers', len(H), 'proved by windows', int(ok.sum()), round(float(ok.mean()), 3), '| moves until proof: median', int(np.median(c[ok])), 'mean', int(c[ok].mean()), '| moves of the whole ladder when it fails: mean', int(c[~ok].mean()) if (~ok).any() else '-')
        for k in sorted(set(kind)): print('  ', k, int((kind == k).sum()), 'proved', int(ok[kind == k].sum()))
        print('   first step (cells, visits) that proves:', {STEPS[j]: int(n) for j, n in sorted(collections.Counter(by[ok].tolist()).items())}); np.savez_compressed('scratch/never/gate1_left.npz', by=by, cost=c)
    if what == 'hard':
        Hs = [np.load(f) for f in sys.argv[2:]]; H = np.concatenate([z['m'][z['need'] >= 5] for z in Hs]); need = np.concatenate([z['need'][z['need'] >= 5] for z in Hs]); q = np.random.default_rng(0).permutation(len(H))[:2500]; by, c = ladder(H[q]); ok = by >= 0; print('machines needing 5 or more classes, sample', len(q), 'proved', round(float(ok.mean()), 4), 'mean moves, failures included', int(c.mean()), 'median', int(np.median(c)))
    print(f'[{time.time() - t0:.0f}s]')
