"""P3. P1(d) missed: with randomised insertion the pair formula never failed in F010. Why: with x_j = sum of the first j position weights, the loss is a piecewise linear function of x whose slopes a_j - t increase, so it is CONVEX in x. A random slot is then no better than the point E[x], which mixing two neighbouring slots attains. So the randomised value is min over x of the largest of convex functions on a line, and for those two worlds always suffice (Helly on a line).
It is not true for losses that merely fall and then rise: losses (0,1,1), (1,0,1), (1,1,0) give 2/3 jointly and 1/2 for each pair.
Forecast: equality in F010 to 1e-7 in all sets (.97), and the counterexample as computed (.99). Unsorted lists: fails (.9)."""
import numpy as np, sys
from scipy.optimize import linprog
r = np.random.default_rng(21); out = []; say = lambda s: (out.append(s), print(s))
def mix(C): m, s = C.shape; return linprog(np.r_[np.zeros(s), 1], A_ub=np.c_[C, -np.ones(m)], b_ub=np.zeros(m), A_eq=[np.r_[np.ones(s), 0]], b_eq=[1], bounds=[(0, None)] * (s + 1)).fun
both = lambda C: (mix(C), max(mix(C[[a, b]]) for a in range(len(C)) for b in range(a, len(C))))
for sort, reps in ((True, 1500), (False, 500)):
    g, lower = [], 0
    for _ in range(reps):
        n, m = r.integers(2, 6), r.integers(3, 7); lam = r.exponential(size=n) + .01; X = r.random((m, n)); X = np.sort(X, 1) if sort else X; c = np.concatenate([np.zeros((m, 1)), np.cumsum(lam * (X - r.random()), 1)], 1); c -= c.min(1, keepdims=True); j, p = both(c); g.append(j - p); lower += j < c.max(0).min() - 1e-9
    say(f'{"sorted" if sort else "unsorted"}: {reps} sets, largest joint - pair {max(g):.1e}, fails in {np.mean(np.array(g) > 1e-7):.1%}; randomising helps the decoder in {lower / reps:.0%}')
say('single dip only: joint %.4f, largest pair %.4f; best fixed slot: joint 1, pair 1' % both(np.array([[0, 1, 1.], [1, 0, 1], [1, 1, 0]])))
open('results/PAIRS/p3.txt', 'w').write('\n'.join(out) + '\n')
