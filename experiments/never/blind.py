"""Size-matched blind controls for rungs.py, and how far many blind descriptions get (exploratory). blind.py match|draws part of"""
import sys, time, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, rungs as X, synth as Y
mode, part, of = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); t0 = time.time(); z = np.load('scratch/never/count2/count2_5_1.npz'); L = np.load('scratch/never/left7.npz'); rng = np.random.default_rng(11); G = {}
for q in (2, 3, 4, 5, 6, 7): G[f'need{q}'] = z['m'][rng.permutation(np.where(z['need'] == q)[0])[:120]]          # same draws as rungs.py
G = {'easy': np.concatenate([G['need3'], G['need4'], G['need5']]), 'hard': L['m'][L['need'] == 99]}; m, k, _ = N.sample(5, 3000, 7, 600000); G['stops'] = m[k > 25][:60]
def matched(e, n, g):      # exits x blind partner, partner grown until the product has at least n classes
    K = 2
    while 1:
        d = Y.prod(e, Y.blind(K, g))
        if len(d) // 2 >= n or K >= 40: return d
        K += 1
for nm, M in G.items():
    for i in range(part, len(M), of):
        g = np.random.default_rng(7000 + i); T = (np.ascontiguousarray(M[i], np.int8), np.ascontiguousarray(N.mirror(M[i]), np.int8)); c = np.zeros(1, np.int64); o = np.zeros(5, int); sz = np.zeros(5, int); first = [0, 0]
        if mode == 'match':
            for t in T:
                e, a3, a4 = Y.make(t, 8, 1, c), Y.make(t, 24, 2, c), Y.make(t, 40, 2, c); b3, b4 = (matched(e, len(a) // 2, g) if len(e) and len(a) else e for a in (a3, a4))
                for j, d in enumerate((e, a3, b3, a4, b4)): o[j] |= Y.ok(t, d); sz[j] += len(d) // 2
        elif nm != 'easy' and i % 4 == part % 4:
            for j, K in enumerate((8, 30)):
                for r in range(1, 21):
                    if any(X.R.check32(X.p(t), 5, X.p(d), K, 300000) == 1 for t in T for d in [Y.blind(K, g)]): first[j] = r; break
        print('B', nm, i, *o, *sz, *first)
print(f'# {time.time() - t0:.0f}s')
