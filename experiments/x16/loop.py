"""Own check of the reviewer's counterexample (REVIEW_X16_X17_THEORY, finding 1): ten lopsided populations, each unambiguous when known, joined in a loop that exchanges two attributes by small steps.
Attribute j = bend(uniform; f_j), bend(x; s, t) = -|x|^exp(s) for x < 0, x^exp(t) for x >= 0. Surfaces bend by at most .05 per side, so one admissible step (h^-1 g) changes a shape by at most .10 per side. A reversal swaps (s, t)."""
import itertools, numpy as np
B = .05; th = np.arange(10) * np.pi / 10; pops = [np.array([[.5 + .3 * np.cos(a), -.5 + .3 * np.sin(a)], [.5 - .3 * np.cos(a), -.5 - .3 * np.sin(a)], [-1, 1.6]]) for a in th]; G = [(p, s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]
def need(P, Q, g):
    """bend per side needed to carry attribute p[j] of P (reversed if s[j] < 0) onto attribute j of Q"""
    p, s = g; return max(np.abs((P[p[j]] if s[j] > 0 else P[p[j]][::-1]) - Q[j]).max() for j in range(3)) / 2
adm = {(i, k): [g for g in G if need(pops[i], pops[k], g) <= B + 1e-12] for i in range(10) for k in range(10)}; I = ((0, 1, 2), (1, 1, 1))
assert all(adm[i, i] == [I] for i in range(10)); print('each population alone: only the identity is admissible; the nearest other turn needs', round(min(need(P, P, g) for P in pops for g in G if g != I) / B, 2), 'times the allowed bend')
assert max(len(v) for v in adm.values()) == 1; print('any two populations: at most one admissible map (so a reader of both surfaces succeeds); linked pairs', sorted((i, k) for (i, k), v in adm.items() if v and i < k))
t = list(range(3))
for i in range(10): p, s = adm[i, (i + 1) % 10][0]; t = [t[p[j]] for j in range(3)]; assert s == (1, 1, 1)
print('once round the loop, attributes', [0, 1, 2], 'have become', t); assert t == [1, 0, 2]
r = np.random.default_rng(0); x = r.uniform(-1, 1, 5); b = lambda x, f: np.where(x < 0, -np.abs(x) ** np.exp(f[0]), np.abs(x) ** np.exp(f[1])); f, d = np.array([.3, -.2]), np.array([.05, -.04]); assert np.allclose(b(b(x, f), d), b(x, f + d)); print('bends add up: checked')
