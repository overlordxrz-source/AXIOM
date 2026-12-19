"""X12 populations, the 48 symmetries of the cube, and exact ceilings. Attributes live in (.05, .95)."""
import sys, itertools, numpy as np
sys.path.insert(0, 'experiments/x11'); from kinds import E
H = [(p, s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]          # 48 signed permutations about the centre .5
def act(h, x): p, s = h; return .5 + (x[:, list(p)] - .5) * np.array(s)
def inv(h): p, s = h; q = np.argsort(p); return tuple(int(i) for i in q), tuple(int(s[i]) for i in q)
def sym(rng, n): return rng.uniform(.05, .95, (n, 3))
def asym(rng, n):
    """independent attributes with three different, lopsided distributions: no signed permutation maps it to itself"""
    m = rng.random(n) < .7; return .05 + .9 * np.stack([rng.beta(1., 3.5, n), rng.beta(6., 2., n), np.where(m, rng.beta(8, 22, n), rng.beta(30, 5, n))], 1)
WORLD = dict(sym=sym, asym=asym)
