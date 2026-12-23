"""Checks for research/foundations/H3/CARRIED_OVER.md: what can a way of discovering, carried into a new field with everything else wiped, save at most? No learner; exact counts and random small families. python experiments/ladder/ceiling.py"""
import numpy as np, math
lg = np.log2; r = np.random.default_rng(1)
print('A. Total surprise saved over a whole field never exceeds the length of what was carried over (bits)')
worst, cnt, viol = -9, 0, 0; neg = 0
for t in range(4000):
    m, N, n = int(r.integers(2, 40)), int(r.integers(2, 30)), int(r.integers(1, 60)); P = r.dirichlet(np.full(N, r.choice([.05, .3, 1.])), m) + 1e-12; P /= P.sum(1, keepdims=True); w = r.dirichlet(np.ones(m)); k = int(r.integers(m)); S = r.choice(N, n, p=P[k])      # field of n problems, solutions drawn from mechanism k; ways of discovering here do not learn inside the field (the hardest case for the fresh learner is still covered)
    L = np.cumsum(lg(P[:, S]), 1); fresh = -np.logaddexp2.reduce(lg(w)[:, None] + L, 0); save = fresh + L[k]; ell = -lg(w[k]); cnt += 1; viol += (save > ell + 1e-9).any(); worst = max(worst, (save / ell).max())
    w2 = np.delete(w, k); w2 /= w2.sum(); L2 = np.delete(L, k, 0); s2 = -np.logaddexp2.reduce(lg(w2)[:, None] + L2, 0) + L[k]; neg += (s2 > ell + 1e-9).any()
print(f'   {cnt} random families: exceeded {viol} times, largest share of the ceiling reached {worst:.3f} | control, fresh learner that lacks this way of discovering: exceeded {neg} times (must be often)')
print('\nB. Exact example. A solution is 8 places filled from 10 signs that are new in every field; the way of discovering is WHICH places are equal (3 groups). Fresh learner: knows that some places are equal, not which.')
def stir(n, k): return sum((-1) ** (k - j) * math.comb(k, j) * j ** n for j in range(k + 1)) // math.factorial(k)
F, V = stir(8, 3), 10 * 9 * 8; print(f'   ways {F} = {lg(F):.1f} bits; candidates per way {V}; without any idea {10 ** 8}'); a, b = (F * V + 1) / 2, (V + 1) / 2
for n in (1, 3, 10, 100, 1000, 10000): print(f'   field of {n:5d} problems: mean tries fresh {a + b * (n - 1):12.0f}, carried over {b * n:10.0f}, ratio {(a + b * (n - 1)) / (b * n):7.2f}; total surprise saved {lg(F):.1f} bits at every length')
print('   whole bill, 20 fields, the first one always from nothing:'); [print(f'     {n:5d} problems each: with carrying over / without = {(a + b * (20 * n - 1)) / (20 * (a + b * (n - 1))):.3f}') for n in (1, 10, 100, 1000, 10000)]
print('\nC. Staircase. A way of discovering of 30 bits, reached in s equal steps, each step rewarded on its own; tries for finding it')
for s in (1, 2, 3, 5, 10): print(f'   {s:2d} steps: {s * 2 ** (30 / s) / 2:14.0f} tries')
print('   3 steps, the middle rung missing:', f'{2 ** 10 / 2 + 2 ** 20 / 2:.0f}', '| rungs there, but every earlier step makes the choice wider (10 bits become 10, 11, 12):', f'{(2 ** 10 + 2 ** 11 + 2 ** 12) / 2:.0f}')
