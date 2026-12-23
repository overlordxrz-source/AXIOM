"""Room 5 (exploratory, 23 December 2026): in the search without memory, how much of the bill is spent on levels that hold no proof (no order can save that), and how much on the level that does? Six fixed orders. No learner."""
import sys, ctypes, time, numpy as np, collections; sys.path.insert(0, 'experiments/never'); import never as N
N.L.lazy.argtypes = [N.P(np.int8), ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_long, N.P(np.int8), N.P(np.int64)]; N.L.lazy.restype = ctypes.c_int
z = np.load(sys.argv[1]); H, need, r = z['m'], z['need'], z['res']; n = H.shape[1] // 2; rng = np.random.default_rng(0); t0 = time.time()
def level(tr, K, vo, ko, B=10**7): d = np.full(32, -1, np.int8); st = np.zeros(2, np.int64); ok = N.L.lazy(tr, n, K, vo, ko, B, d, st); return ok, int(st[0]), d
for q in (4, 5, 6, 7):
    I = np.where(need == q)[0]; I = I[rng.permutation(len(I))[:120]]; tab = np.zeros((6, len(I), 3))
    for a, i in enumerate(I):
        tr = [np.ascontiguousarray(H[i], np.int8), N.mirror(H[i])]
        for o in range(6):
            vo, ko = o % 3, o // 3; low = sum(level(tr[s], K, vo, ko)[1] for K in range(1, q) for s in (0, 1)); hi = 0; found = None
            for s in (0, 1):
                ok, mv, d = level(tr[s], q, vo, ko); hi += mv
                if ok == 1: found = (s, d); break
            tab[o, a] = low, hi, found is not None
    print(f'needs {q}, {len(I)} machines [{time.time() - t0:.0f}s]')
    for o in range(6): print(f'   value order {o % 3}, key order {o // 3}: mean moves below the level {tab[o, :, 0].mean():.0f}, in the level until found {tab[o, :, 1].mean():.0f}, share below {tab[o, :, 0].sum() / tab[o, :, :2].sum():.2f}, found {tab[o, :, 2].mean():.2f}')
