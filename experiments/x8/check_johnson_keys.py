"""Shortest DSL Johnson keys: makespan of the DSL program vs Johnson's rule (writer's r_johnson; optimal by Johnson 1954)
on 2000 random H4 instances (n = 5..30). Negative control: sort by p1 alone (not Johnson) must fail sometimes."""
import sys, numpy as np
sys.path.insert(0, 'experiments/x8'); sys.path.insert(0, 'experiments/x8/heldout')
import dsl, specialists_full
from heldout_families import HELDOUT
F = HELDOUT['H4']; rng = np.random.default_rng(9)
def role(I, k): return ('attr', next(a for a, v in I['attrs'].items() if np.array_equal(v, I['_c'][k])))
keys = {
  'size18 (gate)': lambda p1, p2: ('argsort', ('sub', ('mul', ('sub', 1, ('lt', p1, p2)), ('div', 1, p2)), ('mul', ('lt', p1, p2), ('div', 1, p1)))),
  'size12':        lambda p1, p2: ('argsort', ('sub', ('div', ('le', p2, p1), p2), ('div', ('lt', p1, p2), p1))),
  'size7 1/p2-1/p1 (not Johnson)': lambda p1, p2: ('argsort', ('div', ('sub', p1, p2), ('mul', p1, p2))),
  'control: sort p1': lambda p1, p2: ('argsort', p1),
}
res = {k: 0 for k in keys}
for _ in range(2000):
    I = F.gen(int(rng.integers(5, 31)), rng); p1, p2 = role(I, 'p1'), role(I, 'p2')
    J = min(F.cost(I, specialists_full.run_full(c, I, F.cost)) for c in specialists_full.candidates_full(I, F.cost) if c[0] == 'johnson')
    for k, f in keys.items(): res[k] += F.cost(I, dsl.run(f(p1, p2), I)) <= J + 1e-9
for k, f in keys.items(): print(f'{k}: size {dsl.size(f(("attr","a"),("attr","b")))}, optimal on {res[k]}/2000')
