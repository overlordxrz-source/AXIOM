"""Are the pilot's keys really optimal orders? Brute force over all 5! orders, 200 random instances per problem.
Negative control: the reversed key. Weitzman is an adaptive stopping policy, checked as: expected value of the index
policy = optimal adaptive value by dynamic programming (two-point prizes, n = 4)."""
import sys, itertools, numpy as np
sys.path.insert(0, 'experiments/x9')
from repr_pilot import TRAIN, HELD, draw
K = {**TRAIN, **HELD}
def wc(p, w): return lambda o: float(np.sum(w[o] * np.cumsum(p[o])))
def cost(name, x):
    u, v, w = x.T
    if name == 'spt': return wc(u, np.ones(5))
    if name == 'smith': return wc(u, v)
    if name == 'setup': return wc(u + w, v)
    if name == 'rework': return wc(u / (1 - w), v)                       # expected processing time with geometric rework
    if name == 'twocost': return wc(u, v + w)
    if name == 'stack': return lambda o: float(max((np.r_[0, np.cumsum(u[o])[:-1]] - v[o])))   # top to bottom: weight above minus strength
    if name == 'energy': return lambda o: float(max(np.r_[0, np.cumsum(np.minimum(u, v)[o])[:-1]] + np.maximum(u, v)[o]))  # spend min, need max
    if name == 'series': return lambda o: float(np.sum(u[o] * np.r_[1, np.cumprod(v[o])[:-1]]))   # test cost u, pass probability v, stop at first failure
    if name == 'disc': return lambda o: float(-np.sum(v[o] * np.exp(-2 * np.cumsum(u[o]))))
    if name == 'johnson':
        def f(o):
            a = b = 0
            for j in o: a += u[j]; b = max(a, b) + v[j]
            return b
        return f
rng = np.random.default_rng(8)
for name, key in K.items():
    if name == 'weitzman': continue
    ok = bad = 0
    for _ in range(200):
        x = draw(rng, 5); f = cost(name, x); best = min(f(np.array(o)) for o in itertools.permutations(range(5)))
        k = key(x) if name != 'energy' else key(np.c_[np.minimum(x[:, 0], x[:, 1]), np.maximum(x[:, 0], x[:, 1]), x[:, 2]])
        o = np.argsort(k); ok += f(o) <= best + 1e-9; bad += f(o[::-1]) <= best + 1e-9
    print(f'{name:9s} key order optimal {ok}/200, reversed {bad}/200')
ok = 0   # Weitzman: prize 1 with prob w... reservation value v - u/w for prize v with probability w, cost u (else 0)
for _ in range(200):
    x = draw(rng, 4); u, v, w = x.T; z = v - u / w
    from functools import lru_cache
    @lru_cache(None)
    def V(left, y): return max([y] + [-u[i] + w[i] * V(left - {i}, max(y, v[i])) + (1 - w[i]) * V(left - {i}, y) for i in left])
    def I(left, y):
        if not left: return y
        i = max(left, key=lambda j: z[j])
        return y if z[i] <= y else -u[i] + w[i] * I(left - {i}, max(y, v[i])) + (1 - w[i]) * I(left - {i}, y)
    S = frozenset(range(4)); ok += abs(V(S, 0.) - I(S, 0.)) < 1e-9
print(f'weitzman  index policy optimal {ok}/200')
