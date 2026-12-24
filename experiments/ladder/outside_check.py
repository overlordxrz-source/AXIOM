"""Own check of the outside review of 24 December (research/external/2026-12-24_limit_review), parts 1 and 2. Exact fractions, no code of the review used. python experiments/ladder/outside_check.py
A solver that knows nothing about 'ways as blocks': an action is ANY set of B candidates, the state is the belief over ways, each problem draws a fresh target. first(h) = least mean of min(first success, h); solves(h) = most problems solved in h, by backward induction over all sets."""
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations
import math, random
def world(P, B):                                                                     # P[i][c] = chance that way i puts the target at candidate c
    C = [c for c in range(len(P[0])) if any(p[c] for p in P)]; acts = list(combinations(C, min(B, len(C))))
    def norm(u): s = sum(u); return (s, tuple(x / s for x in u)) if s else (0, u)
    def miss(u, A): return tuple(x * (1 - sum(p[c] for c in A)) for x, p in zip(u, P))
    @lru_cache(None)
    def first(u, h):
        if not h: return Fr(0)
        return 1 + min(s * first(v, h - 1) if s else 0 for s, v in (norm(m) for m in {miss(u, A) for A in acts}))
    @lru_cache(None)
    def solves(u, h):
        if not h: return Fr(0)
        best = Fr(0)
        for A in acts:
            t = Fr(0)
            for c in A:
                s, v = norm(tuple(x * p[c] for x, p in zip(u, P)))
                if s: t += s * (1 + solves(v, h - 1))
            s, v = norm(miss(u, A)); t += s * solves(v, h - 1) if s else 0; best = max(best, t)
        return best
    @lru_cache(None)
    def solves_if_first_optimal(u, h, hit=False):                                     # most solves among plans that are also optimal for first(h) until the first success
        if not h: return Fr(0)
        if hit: return solves(u, h)
        goal, best = first(u, h), Fr(-1)
        for A in acts:
            s, v = norm(miss(u, A))
            if 1 + (s * first(v, h - 1) if s else 0) != goal: continue
            t = s * solves_if_first_optimal(v, h - 1) if s else Fr(0)
            for c in A:
                z, w = norm(tuple(x * p[c] for x, p in zip(u, P)))
                if z: t += z * (1 + solves(w, h - 1))
            best = max(best, t)
        return best
    return first, solves, solves_if_first_optimal
def blocks(V):
    P, k = [], 0
    for v in V: P.append([Fr(1, v) if k <= c < k + v else Fr(0) for c in range(sum(V))]); k += v
    return P
def S(N, q, t): a, r = divmod(t, N); return (1 - q) ** a * (1 - r * q / N)
print('1. disjoint ways, all sets of B candidates, against the formulas of the review')
bad = n = 0
for N, V, H in ((2, 1, 6), (2, 2, 6), (2, 3, 5), (2, 4, 4), (3, 1, 6), (3, 2, 5), (3, 3, 4), (4, 1, 6), (4, 2, 4)):
    for B in range(1, V + 1):
        f, g, _ = world(blocks([V] * N), B); u = (Fr(1, N),) * N; q = Fr(B, V)
        for h in range(1, H + 1): n += 1; bad += f(u, h) != sum(S(N, q, t) for t in range(h)) or g(u, h) != 1 - S(N, q, h) + q * (h - sum(S(N, q, t) for t in range(h)))
print(f'   {n} cases, different: {bad}'); wrong = sum(world(blocks([V] * N), 1)[0]((Fr(1, N),) * N, 4) != sum(S(N, Fr(1, V), t) + Fr(t, 1000) for t in range(4)) for N, V in ((2, 2), (3, 2))); print(f'   control, formula changed by a thousandth: different in {wrong} of 2')
q = Fr(72, 720); print('   90 ways, 72 of 720 tries: mean first success', float(90 / q - Fr(89, 2)), '| solved in 400:', round(float(1 - S(90, q, 400) + q * (400 - sum(S(90, q, t) for t in range(400)))), 3), '| long-run deficit', float(89 * (1 - q / 2)))
print('   the same fixed target on every problem (no redraw), 2 ways of 2, B = 1: mean first success', float(Fr(1 + 2 + 3 + 4, 4)), 'instead of', float(2 / Fr(1, 2) - Fr(1, 2)))
print('2. unequal numbers of candidates: is the plan that is best for the FIRST success also best for ALL solves?')
found = []
for V in ((1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (1, 2, 3)):
    for w in ((1, 1), (1, 2), (1, 3), (2, 3), (1, 4), (2, 5), (1, 1, 1), (1, 2, 3)):
        if len(w) != len(V): continue
        f, g, b = world(blocks(V), 1); u = tuple(Fr(x, sum(w)) for x in w)
        for h in range(2, 6):
            if b(u, h) < g(u, h): found.append((V, w, h, b(u, h), g(u, h)))
print(f'   no in {len(found)} settings; first ones (sizes, weights, problems, solves with first-best plan, most solves):', [(V, w, h, str(x), str(y)) for V, w, h, x, y in found[:3]])
print('3. overlapping supports: the review\'s example (.36,.64,0) and (.36,0,.64), one try')
P = [[Fr(36, 100), Fr(64, 100), Fr(0)], [Fr(36, 100), Fr(0), Fr(64, 100)]]; f, g, _ = world(P, 1); u = (Fr(1, 2),) * 2; t, x = [], u
def tail(plan, H):
    u, s = (Fr(1, 2),) * 2, Fr(0)
    for h in range(H): s += sum(u); u = tuple(a * (1 - p[plan(h)]) for a, p in zip(u, P))
    return s
for h in (4, 8, 12): print(f'   {h} problems: optimum {float(f(u, h)):.4f}, always a {float(tail(lambda k: 0, h)):.4f}, b and c in turn {float(tail(lambda k: 1 + k % 2, h)):.4f}')
print(f'   long run: always a {25 / 9:.4f}, in turn {21 / 8:.4f}; solves in 6 problems: optimum {float(g(u, 6)):.3f}, always a {6 * .36:.3f}')
print('4. zero gap on what is observed, yet a deficit that grows: worlds (.4,.1,.25,.25) and (.4,.6,0,0), one try')
P = [[Fr(8, 20), Fr(2, 20), Fr(5, 20), Fr(5, 20)], [Fr(8, 20), Fr(12, 20), Fr(0), Fr(0)]]; f, g, _ = world(P, 1)
for h in (2, 4, 6, 8):
    know = (h * Fr(8, 20) + h * Fr(12, 20)) / 2; print(f'   {h} problems: knows the world {float(know):.2f}, most probable first (always a) {float(h * Fr(8, 20)):.2f}, best newcomer {float(g(u, h)):.3f} | deficit greedy {float(know - h * Fr(8, 20)):.2f}, best {float(know - g(u, h)):.3f}')
rng = random.Random(1); n = 4000; tot = 0.
for _ in range(300):                                                                  # long run: first try the informative b until the odds are 99 to 1, then use the better one
    w = rng.randrange(2); p = .5; s = 0
    for k in range(n):
        if .01 < p < .99: hit = rng.random() < (.1, .6)[w]; a, b = ((.6, .1) if hit else (.4, .9)); p = p * a / (p * a + (1 - p) * b)
        else: hit = rng.random() < (.4 if p < .5 else (.1, .6)[w])
        s += hit
    tot += (.4, .6)[w] * n - s
print(f'   {n} problems, 300 lives: deficit of a newcomer that tests b first {tot / 300:.1f} solves; of the greedy one {.1 * n:.0f}')
print('5. from surprise to misses and tries, answers shown (random mixtures, 8 candidates, 30 problems)')
v = [0, 0, 0]; near = 0.
for r in range(3000):
    k, B, n = 5, rng.randrange(2, 8), 30; W = [rng.random() ** 3 for _ in range(k)]; W = [x / sum(W) for x in W]
    M = [[[rng.random() ** 6 + 1e-9 for _ in range(8)] for _ in range(n)] for _ in range(k)]; M = [[[x / sum(d) for x in d] for d in m] for m in M]; post, L, miss, T = W[:], 0., 0, 0
    for t in range(n):
        s = rng.choices(range(8), M[0][t])[0]; Q = [sum(post[j] * M[j][t][c] for j in range(k)) for c in range(8)]; rank = sorted(range(8), key=lambda c: -Q[c]).index(s) + 1
        miss += rank > B; T += min(rank, B); L -= math.log2(M[0][t][s]); post = [post[j] * M[j][t][s] / Q[s] for j in range(k)]
    b = math.log2(1 / W[0]); X = L + b; near = max(near, miss * math.log2(B + 1) / X); v[0] += miss > X / math.log2(B + 1) + 1e-9; v[1] += T > n + (B - 1) * X / math.log2(B) + 1e-9; v[2] += miss > .25 * X / math.log2(B + 1)
print(f'   misses above the limit {v[0]} of 3000, tries above {v[1]}; control, limit cut to a quarter: {v[2]} above; closest approach {near:.2f} of the limit')
print('   lost solves for 90 equal ways and 400 problems, answers shown: limit', round(math.sqrt(2 * 400 * math.log(90)), 1), '| true deficit at most', round(1 * (1 - 1 / 90), 2), 'solve, since the first shown answer gives the way away')
