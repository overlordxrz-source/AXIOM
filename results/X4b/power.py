"""Before registration: pass rate of Q1's test under assumed start-level success, best of 3 starts by validation, 2 targets."""
import numpy as np
from itertools import combinations
def C(n): return np.array([[i in c for i in range(2*n)] for c in combinations(range(2*n), n)], float)
def sim(n, rate, reps=1500, seed=0):
    g = np.random.default_rng(seed); M = C(n); q1 = add = kill3 = 0
    def own(): x = np.where(g.random((n, 2, 3)) < rate, g.normal(.95, .02, (n, 2, 3)), g.uniform(.01, .23, (n, 2, 3))); return x.max(2).mean(1)
    def off(): return g.uniform(.01, .24, (n, 2, 3)).max(2).mean(1)
    def win():
        a = own()
        for b in (off(), off()):
            v = np.r_[a, b]; 
            if np.mean(M@v >= a.sum()-1e-12) > .01 or a.mean()-b.mean() < .2: return False
        return True
    for _ in range(reps):
        x, y = win(), win(); add += x; q1 += x and y
    return add/reps, q1/reps
for n in (6, 8):
    for rate in (.2, .33, .45): print('bodies', n, 'start success', rate, 'P(add wins) %.2f  P(Q1) %.2f' % sim(n, rate))
