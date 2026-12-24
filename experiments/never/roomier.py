"""After the fact, changes no stop rule: the supplied rule with room for 1,000 classes instead of 200, against random descriptions at the rule's own mean cost, on the same 254 hard machines. roomier.py part of | read"""
import sys, os, glob, subprocess, ctypes, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, k0 as K, blindcost as B
D = os.path.dirname(N.LIB); O = os.path.join(D, 'roomier.dylib'); p = lambda a: a.ctypes.data_as(ctypes.c_void_p)
if not os.path.exists(O):      # react32.cpp with its checker's move count handed out, nothing else changed
    s = open('experiments/never/react32.cpp').read(); a, b = 'const int32_t *d, int na, long bud) {', 'long mv = 0;'; assert s.count(a) == s.count(b) == 1; s = s.replace(a, a.replace('long bud', 'long bud, long *out')).replace(b, 'long &mv = *out; mv = 0;').replace('"react.cpp"', f'"{os.path.abspath("experiments/never/react.cpp")}"')
    t = f'{D}/roomier{os.getpid()}'; open(t + '.cpp', 'w').write(s); subprocess.run(['c++', '-O2', '-shared', '-fPIC', '-std=c++17', '-o', t, t + '.cpp'], check=True); os.remove(t + '.cpp'); os.replace(t, O)
R = ctypes.CDLL(O); R.check32.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_long, ctypes.c_void_p]
def ladder(x, cap):
    c = 0; T = (np.ascontiguousarray(x, np.int8), np.ascontiguousarray(N.mirror(x), np.int8))
    for k, L in K.STEPS:
        for t in T:
            d = np.zeros(2 * cap, np.int32); m = np.zeros(1, np.int64); na = R.react32(p(t), len(t) // 2, k, L, cap, p(d), p(m)); c += int(m[0])
            if na: r = R.check32(p(t), len(t) // 2, p(d), na, 3 * 10 ** 7, p(m)); c += int(m[0])
            if na and r == 1: return 1, c
    return 0, c
z = np.load('scratch/never/left7.npz'); I = np.where(z['need'] == 99)[0]
if sys.argv[1] != 'read':
    part, of = int(sys.argv[1]), int(sys.argv[2])
    for i in I[part::of]: print('R', i, *ladder(z['m'][i], 200), *ladder(z['m'][i], 1000), flush=True)
else:
    A = np.array(sorted([int(v) for v in l.split()[1:]] for f in glob.glob('scratch/never/rm_[0-4].txt') for l in open(f) if l[0] == 'R')); o = np.load('scratch/never/k0_left.npz')['o'][A[:, 0]]; C = {int(x[1]): list(map(int, x[2:]))[0::2] for f in glob.glob('scratch/never/bc_[0-4].txt') for x in [l.split() for l in open(f)] if x[0] == 'C'}; X = np.array([C[i] for i in A[:, 0]]); X = np.where(X > 0, X, np.inf)
    print(f'{len(A)} hard machines | control, room 200: proved {A[:, 1].sum()} (stored run {(o[:, 0] >= 0).sum()}), same verdict on {(A[:, 1] == (o[:, 0] >= 0)).sum()}, mean moves {A[:, 2].mean():.0f} (stored {o[:, 3].mean():.0f})'); mean = A[:, 4].mean(); out = []
    for j in range(X.shape[1]):
        lo, hi = 1., 1e6
        for _ in range(50): mid = (lo * hi) ** .5; lo, hi = (mid, hi) if np.minimum(X[:, j], mid).mean() < mean else (lo, mid)
        out.append((B.KS[j], int((X[:, j] <= lo).sum()), int(np.minimum(X[:, j], lo).mean())))
    print(f'room 1000: proved {A[:, 3].sum()} at {mean:.0f} moves on average; random descriptions at that mean cost, or at their full run where they never reach it (classes, proved, mean moves): {out}')
