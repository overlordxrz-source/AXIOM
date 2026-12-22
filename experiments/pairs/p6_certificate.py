"""P6. Carry a policy together with a short proof that it is best.
Known tool: for 'make the worst surviving item as light as possible', the best value equals the largest v for which some set B of items, all of weight >= v, is hit by EVERY choice (bottleneck duality, Edmonds and Fulkerson 1970, from memory). Here items are conflicts (rows) and choices are two-read policies: B is a set of conflicts of which every policy leaves at least one unresolved.
Use for transfer (my step): take the source's best policy T and its set B to the target. Then L_t(T) is a true upper bound and min of W_t over B a true lower bound, so the excess of T is at most L_t(T) - min_B W_t. Nothing has to be solved on the target, and the bound is never worse than the inversion bound (rows surviving T weigh at most V_s, rows of B at least V_s).
Forecast: gap never below the true excess (.99) and never above the inversion bound (.98); smallest B has at most 10 conflicts for n=4, 4 price levels, against 630 pairs (.6); where the policy really is optimal on the target, the gap is 0 in at least a third of cases with the same lists (.5)."""
import numpy as np, itertools
from scipy.optimize import milp, LinearConstraint, Bounds
src = open('experiments/pairs/p2_transfer.py').read(); i = src.index('import numpy'); j = src.index('n, g = 4, 4; w1 = 0'); exec(src[i:j]); r = np.random.default_rng(99)
def policies(n, g): return [(q, p) for q in range(n) for p in itertools.product([k for k in range(n) if k != q], repeat=g)]
def survive(P, g, pol): q, p = pol; z = P[:, q]; ok = z < g; k = np.array(list(p) + [0])[z]; return ok & (P[np.arange(len(P)), k] < g)
def proof(T, g, POL):
    W, rows = table(T, g); n = T[0].shape[1]; P = (rows[:, None] // (g + 1) ** np.arange(n)) % (g + 1); S = np.stack([survive(P, g, p) for p in POL]); w = W[rows]; L = np.where(S, w, 0).max(1); V = L.min(); c = w >= V - 1e-12
    if V < 1e-12: return W, V, POL[int(L.argmin())], None
    A = np.unique(S[:, c].astype(float), axis=0); m = milp(np.ones(int(c.sum())), constraints=LinearConstraint(A, 1), integrality=np.ones(int(c.sum())), bounds=Bounds(0, 1), options=dict(time_limit=5)); return W, V, POL[int(L.argmin())], rows[c][m.x > .5]
for n, g in ((3, 3), (3, 4), (3, 5), (4, 3), (4, 4)):
    T = task(grid(n, g), g, np.ones(n)); POL = policies(n, g); _, V, _, B = proof(T, g, POL); N = len(T[0]); say(f'n={n}, {g} price levels, equal weights: {len(POL)} policies, {N * (N + 1) // 2} pairs; best value {V:.4f}; smallest proof uses {len(B)} conflicts')
n, g = 4, 4; POL = policies(n, g); G = grid(n, g); res = {0: [], 1: []}; sz = []
for i in range(500):
    near = i % 2; X = G if near else None; A = task(G if near else G[np.sort(r.choice(35, r.integers(15, 36), False))], g, r.exponential(size=n) + .05); B = task(G if near else G[np.sort(r.choice(35, r.integers(15, 36), False))], g, r.exponential(size=n) + .05)
    Wa, Va, pol, cert = proof(A, g, POL)
    if cert is None: continue
    Wb, rb = table(B, g); up = value(B, *pol); low = Wb[cert].min(); ex = up - solve(B, g)[0]; res[near].append((ex, up - low, inversion(Wa, Wb, np.union1d(np.flatnonzero(Wa), rb)), Wb.max())); sz.append(len(cert))
say(f'proof size over random sources: median {np.median(sz):.0f}, largest {max(sz)}')
for near in (1, 0): e, gp, iv, sc = np.array(res[near]).T; say(f'{"same lists, new weights" if near else "other lists, new weights"}: {len(e)} transfers; gap below true excess {int((gp < e - 1e-9).sum())}, above inversion bound {int((gp > iv + 1e-9).sum())}; median excess {np.median(e / sc):.3f}, certified gap {np.median(gp / sc):.3f}, inversion {np.median(iv / sc):.3f} (share of worst possible loss); policy truly optimal {np.mean(e < 1e-9):.0%}, proved so without solving in {np.mean(gp[e < 1e-9] < 1e-9):.0%} of those')
open('results/PAIRS/p6.txt', 'w').write('\n'.join(out) + '\n')
