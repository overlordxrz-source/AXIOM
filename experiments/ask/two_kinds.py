"""Paper count for a second KIND of domain in KEYS: is anything left open? Kind A has taught s line rules (one per stored rule, at most one is right in kind B). In kind B it is not said which of the two names feeds which half (2 ways), nor by which of J re-codings the names are written. First domain of kind B only: afterwards the right link is known (a wrong one survives with chance 1 in 961).
Arm: half its chances on a fresh start, half spread evenly over the s*2*J links. python experiments/ask/two_kinds.py LIVES SEED"""
import sys, numpy as np
sys.path.insert(0, 'experiments/ask'); from keys import P, B, bill
n, s0 = int(sys.argv[1]), int(sys.argv[2])
print('stored rules, re-codings | links to try | questions in the first domain of kind B: link holds, no link holds (all stored rules mislead), fresh start')
for s, J in ((1, 1), (2, 1), (2, 31), (8, 1), (8, 31), (64, 31)):
    R = []
    for z in range(s0, s0 + n):
        g = np.random.default_rng([z, s, J]); h = np.random.default_rng([z, 9]); u = g.integers(0, P, 2); bits = g.random(B) < .5; w = np.zeros(P * P); one = np.full(P * P, 1 / P / P)
        a, b = g.integers(1, P, (s, 2)), g.integers(0, P, (s, 2)); sh = np.arange(J)
        L = [((a[r, 0] * (u[o] + t) + b[r, 0]) % P) * P + (a[r, 1] * (u[1 - o] + t) + b[r, 1]) % P for r in range(s) for o in (0, 1) for t in sh]
        np.add.at(w, L, 1 / len(L)); w = .5 * one + .5 * w
        R.append([bill(w, int(g.choice(L)), bits, h), bill(w, int(g.integers(P * P)), bits, h), bill(one, int(g.integers(P * P)), bits, h)])
    m = np.mean(R, 0); print(f'{s:3d} {J:3d} | {2 * s * J:5d} | {m[0]:7.0f} {m[1]:7.0f} {m[2]:7.0f}', flush=True)
