"""Gate K0 (exploratory, 23 December 2026): does the problem itself give the description away? react.cpp builds a description from the machine's own reactions; no experience, no named kind. Every failed try charged. k0.py control | left"""
import sys, os, subprocess, ctypes, time, collections, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N
S = os.path.join(N.HERE, 'react.cpp'); O = os.path.join(os.path.dirname(N.LIB), 'react.dylib')
if not os.path.exists(O) or os.path.getmtime(O) < os.path.getmtime(S): subprocess.run(['c++', '-O2', '-shared', '-fPIC', '-std=c++17', '-o', O + str(os.getpid()), S], check=True); os.replace(O + str(os.getpid()), O)
R = ctypes.CDLL(O); p = lambda a: a.ctypes.data_as(ctypes.c_void_p); STEPS = [(k, L) for k in (1, 2, 3, 4) for L in (50, 400)]
def build(tr, k, L, cap=200): tr = np.ascontiguousarray(tr, np.int8); d = np.zeros(2 * cap, np.uint8); c = np.zeros(1, np.int64); na = R.react(p(tr), len(tr) // 2, k, L, cap, p(d), p(c)); return d[:2 * na].copy(), int(c[0])
def ladder(tr):
    t = [np.ascontiguousarray(tr, np.int8), N.mirror(tr)]; c = 0
    for j, (k, L) in enumerate(STEPS):
        for s in (0, 1):
            d, mv = build(t[s], k, L); c += mv
            if len(d): ok, mv = N.closure(t[s], d); c += mv
            if len(d) and ok == 1: return j, s, len(d) // 2, c
    return -1, 0, 0, c
if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'control':
        m, k, _ = N.sample(5, 3000, 7, 600000); late = m[k > 25]; w = [ladder(x)[0] for x in late]; print('machines that stop, after more than 25 steps:', len(late), 'wrongly proved:', sum(a >= 0 for a in w)); z = np.load('scratch/never/count2/count2_5_1.npz')
        for q in (2, 5): I = np.where(z['need'] == q)[0][:300]; o = [ladder(z['m'][i]) for i in I]; print(f'machines needing {q} classes, proved from their own reactions: {np.mean([a[0] >= 0 for a in o]):.3f}, moves median {np.median([a[3] for a in o]):.0f}')
    else:
        z, g, b = np.load('scratch/never/left7.npz'), np.load('scratch/never/gate1_left.npz'), np.load('scratch/never/gate1b_left.npz'); o = np.array([ladder(x) for x in z['m']]); ok = o[:, 0] >= 0; win = g['by'] >= 0; blk = np.zeros(len(ok), bool); blk[np.where(~win)[0]] = b['by'] >= 0; none = z['need'] == 99
        for nm, s in (('all leftovers', win | True), ('opened by windows', win), ('opened by blocks only (the 110)', blk), ('opened by neither', ~win & ~blk), ('no automaton up to 7 found', none)): print(f'{nm}: {s.sum()}, proved from own reactions {ok[s].sum()} ({ok[s].mean():.2f}); classes used: median {np.median(o[s & ok, 2]) if (s & ok).any() else 0:.0f}, largest {o[s & ok, 2].max() if (s & ok).any() else 0}; moves: median when proved {np.median(o[s & ok, 3]) if (s & ok).any() else 0:.0f}, mean failures included {o[s, 3].mean():.0f}')
        print('first step (depth, longest stay) that proves:', {STEPS[j]: n for j, n in sorted(collections.Counter(o[ok, 0].tolist()).items())}); c = b['cost'][b['by'] >= 0]; print(f'blocks on the 110: median {np.median(c):.0f}, mean {c.mean():.0f} moves'); np.savez_compressed('scratch/never/k0_left.npz', o=o)
    print(f'[{time.time() - t0:.0f}s]')
