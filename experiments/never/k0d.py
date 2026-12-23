"""Own check of the review of K0: more room than 200 classes, with a separate sparse checker. k0d.py part of | control"""
import sys, os, subprocess, ctypes, time, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, k0 as K
S = 'experiments/never/react32.cpp'; O = os.path.join(os.path.dirname(N.LIB), 'react32.dylib')
if not os.path.exists(O) or os.path.getmtime(O) < os.path.getmtime(S): subprocess.run(['c++', '-O2', '-shared', '-fPIC', '-std=c++17', '-o', O + str(os.getpid()), S], check=True); os.replace(O + str(os.getpid()), O)
R = ctypes.CDLL(O); p = lambda a: a.ctypes.data_as(ctypes.c_void_p); R.check32.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_long]
def build(t, k, L, cap): d = np.zeros(2 * cap, np.int32); c = np.zeros(1, np.int64); na = R.react32(p(t), len(t) // 2, k, L, cap, p(d), p(c)); return d[:2 * na].copy()
def chk(t, d, bud=3 * 10 ** 7): return R.check32(p(t), len(t) // 2, p(d), len(d) // 2, bud)
two = lambda x: (np.ascontiguousarray(x, np.int8), np.ascontiguousarray(N.mirror(x), np.int8)); t0 = time.time(); z, o = np.load('scratch/never/left7.npz'), np.load('scratch/never/k0_left.npz')['o']
if sys.argv[1] == 'control':
    m, k, _ = N.sample(5, 3000, 7, 600000); late = m[k > 25]; w = [any(len(d) and chk(t, d) == 1 for k_, L in K.STEPS for t in two(x) for d in [build(t, k_, L, 1000)]) for x in late]; print('stopping machines:', len(late), 'wrongly proved with room for 1000:', sum(w))
    a = [(chk(t, d.astype(np.int32)), N.closure(t, d)[0]) for x in list(late[:80]) + list(z['m'][:80]) for t in two(x) for d in (N.suffix(3), K.build(t, 2, 50)[0]) if len(d)]; print('sparse checker = closure():', sum(x == y for x, y in a), 'of', len(a), 'accepted', sum(x for x, y in a))
else:
    part, of = int(sys.argv[1]), int(sys.argv[2]); F = np.where(o[:, 0] < 0)[0][part::of]; g, b = np.load('scratch/never/gate1_left.npz')['by'] >= 0, np.load('scratch/never/gate1b_left.npz')['by'] >= 0; blk = np.zeros(len(g), bool); blk[np.where(~g)[0]] = b
    for i in F:
        best = 0; over = 0
        for k, L in K.STEPS:
            for t in two(z['m'][i]):
                d = build(t, k, L, 4000)
                if len(d) and (not best or len(d) // 2 < best): r = chk(t, d); over += r < 0; best = len(d) // 2 if r == 1 else best
        print('M', i, int(blk[i]), int(g[i]), best, over)
print(f'# [{time.time() - t0:.0f}s]')
