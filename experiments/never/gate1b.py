"""Gate 1b (exploratory, 23 December 2026): repeated blocks, the second kind invented by people, on what stored automata, last-k-symbols and windows leave open. gate1b.py control | left"""
import sys, os, subprocess, ctypes, time, collections, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N
S = os.path.join(N.HERE, 'blocks.cpp'); O = os.path.join(os.path.dirname(N.LIB), 'blocks.dylib')
if not os.path.exists(O) or os.path.getmtime(O) < os.path.getmtime(S): subprocess.run(['c++', '-O2', '-shared', '-fPIC', '-std=c++17', '-o', O + str(os.getpid()), S], check=True); os.replace(O + str(os.getpid()), O)
W = ctypes.CDLL(O); p = lambda a: a.ctypes.data_as(ctypes.c_void_p)
def blocks(m, l, T, cap=3000, maxstep=2000): m = np.ascontiguousarray(m, np.int8); r = np.zeros(len(m), np.int8); c = np.zeros(len(m), np.int64); W.blocks_many(p(m), ctypes.c_long(len(m)), m.shape[1] // 2, l, T, cap, maxstep, p(r), p(c)); return r, c
STEPS = sorted([(l, T) for l in range(1, 17) for T in (2, 3, 4)], key=lambda x: (x[0] * x[1], x))
def ladder(H, steps=STEPS, **kw):
    op = np.arange(len(H)); by, cost = np.full(len(H), -1), np.zeros(len(H))
    for j, (l, T) in enumerate(steps):
        if len(op): r, c = blocks(H[op], l, T, **kw); cost[op] += c; by[op[r == 1]] = j; op = op[r != 1]
    return by, cost
if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'control':
        m, k, _ = N.sample(5, 3000, 7, 600000); late = m[k > 25]; by, c = ladder(late, cap=1000); print('machines that stop, after more than 25 steps:', len(late), 'wrongly proved:', int((by >= 0).sum())); z = np.load('scratch/never/count2/count2_5_1.npz'); q = np.where(z['need'] == 2)[0][:1500]; by, c = ladder(z['m'][q]); print('machines with a 2-class automaton proved by blocks:', round(float((by >= 0).mean()), 3), 'mean moves', int(c.mean()))
    else:
        z, g = np.load('scratch/never/left7.npz'), np.load('scratch/never/gate1_left.npz'); kind = np.array(['needs ' + str(q) if q < 99 else 'none up to 7' if r == 0 else 'budget' for q, r in zip(z['need'], z['res'][:, 0])])
        for name, s in (('left by windows too', g['by'] < 0), ('settled by windows', g['by'] >= 0)):
            by, c = ladder(z['m'][s]); ok = by >= 0; print(f'{name}: {s.sum()} machines in {len(set(z["branch"][s].tolist()))} branches; proved by blocks {ok.sum()} ({ok.mean():.3f}); moves until proof: median {np.median(c[ok]):.0f}, mean {c[ok].mean():.0f}; whole ladder when it fails: mean {c[~ok].mean() if (~ok).any() else 0:.0f}')
            for k in sorted(set(kind[s])): print('  ', k, int((kind[s] == k).sum()), 'proved', int(ok[kind[s] == k].sum()))
            print('   block length, threshold that proves first:', {STEPS[j]: n for j, n in collections.Counter(by[ok].tolist()).most_common(12)}); 
            if 'left' in name: np.savez_compressed('scratch/never/gate1b_left.npz', m=z['m'][s], branch=z['branch'][s], kind=kind[s], by=by, cost=c); print('   still open:', [N.text(x) for x in z['m'][s][~ok][:8]])
    print(f'[{time.time() - t0:.0f}s]')
