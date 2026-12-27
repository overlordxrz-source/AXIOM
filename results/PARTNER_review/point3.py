"""Subject 2: point 3 of REVIEW_ASTRA_ROADMAP."""
import itertools as I, random
from functools import lru_cache
random.seed(7); B3 = list(I.product((0, 1), repeat=3))
ops = {'smaller': lambda x, y, z: x & y, 'larger': lambda x, y, z: x | y, 'majority': lambda x, y, z: (x+y+z) // 2, 'sum of three': lambda x, y, z: x ^ y ^ z}
kept = lambda R, f: all(tuple(f(*c) for c in zip(*t)) in R for t in I.product(R, repeat=3))
NOR = {t for t in B3 if t[0] == int(t[1] == 0 and t[2] == 0)}; print('1. her rule', sorted(NOR), 'kept by', [k for k, f in ops.items() if kept(NOR, f)])
# 2. every single kind of three answers: kept by none of the four => only trivial (projection) idempotent operations of three arguments are left (then it expresses everything)
idem = []
for bits in I.product((0, 1), repeat=6): d = dict(zip([b for b in B3 if 0 < sum(b) < 3], bits)); d[0, 0, 0] = 0; d[1, 1, 1] = 1; idem.append(lambda x, y, z, d=d: d[x, y, z])
none = bad = 0
for m in range(1, 256):
    R = {B3[i] for i in range(8) if m >> i & 1}
    if not any(kept(R, f) for f in ops.values()): none += 1; bad += sum(kept(R, f) for f in idem) != 3
print('2. kinds with three places:', none, 'of 255 kept by none; of these with a non-trivial operation left:', bad)
K1 = {t for t in B3 if t != (1, 1, 1)}; K2 = {t for t in B3 if t != (0, 0, 0)}
print('3. two kinds, each kept by one of the four:', [k for k, f in ops.items() if kept(K1, f)], [k for k, f in ops.items() if kept(K2, f)], '; one operation keeping BOTH:', [k for k, f in ops.items() if kept(K1, f) and kept(K2, f)])
# 4. the reduction with her rule only: triples (u,v,w): u = yes iff v = w = no; constants are known answers
def build(cl):
    trip = []; fresh = [0]
    def nor(v, w): fresh[0] += 1; u = f'g{fresh[0]}'; trip.append((u, v, w)); return u
    OR = lambda v, w: nor(nor(v, w), 'zero'); NOT = lambda v: nor(v, 'zero'); out = []
    for c in cl:
        o = NOT('q')
        for v, s in c: o = OR(o, v if s else NOT(v))
        trip[-1] = ('one',) + trip[-1][1:]                 # the last gate must say yes: a known answer
    return trip
def pairs(cl, n):
    trip = build(cl); got = set(); some = False
    for vals in I.product((0, 1), repeat=n+2):
        a = dict(zip([f'v{i}' for i in range(n)] + ['q', 'p'], vals)); a['zero'] = 0; a['one'] = 1; ok = True
        for u, v, w in trip:
            x = int(a[v] == 0 and a[w] == 0)
            if a.setdefault(u, x) != x: ok = False; break
        if ok: got.add((a['p'], a['q']))
    return got
tally = {}
for _ in range(600):
    n = random.choice((3, 4)); cl = [[(f'v{i}', random.randint(0, 1)) for i in random.sample(range(n), 3)] for _ in range(random.randint(6, 40))]
    sat = any(all(any(v[int(x[1:])] == s for x, s in c) for c in cl) for v in I.product((0, 1), repeat=n)); g = pairs(cl, n)
    key = (sat, len(g) > 0, any(q for _, q in g), len(g) == 4); tally[key] = tally.get(key, 0) + 1
print('4. (hard puzzle solvable, a setting exists, q can be yes, p and q show four pairs): count', tally)
# 5. does crossing of pairs decide the asking cost?
def cost(R):
    n = len(R[0])
    lst = next(k for k in range(n+1) if any(len({tuple(s[i] for i in c) for s in R}) == len(R) for c in I.combinations(range(n), k)))
    @lru_cache(None)
    def f(S): return 0 if len(S) < 2 else len(S) + min(f(tuple(s for s in S if s[i])) + f(tuple(s for s in S if not s[i])) for i in range(n) if 0 < sum(s[i] for s in S) < len(S))
    return lst, f(tuple(R))
cross = lambda R: tuple(len({(s[i], s[j]) for s in R}) == 4 for i, j in I.combinations(range(len(R[0])), 2))
for N, n in ((4, 3), (5, 4), (6, 4), (8, 4)):
    D = {}
    for R in I.combinations(list(I.product((0, 1), repeat=n)), N): D.setdefault((cross(R), tuple(sum(s[i] for s in R) for i in range(n))), {}).setdefault(cost(R), R)
    mix = [(k, v) for k, v in D.items() if len(v) > 1]; print(f'5. {N} settings, {n} questions: {len(D)} classes of (which pairs cross, yes counts); classes with more than one cost (list, total of free choice): {len(mix)}', ('e.g. ' + str({c: [''.join(map(str, s)) for s in R] for c, R in mix[0][1].items()}) + ' crossing ' + str(mix[0][0][0])) if mix else '')
print('   same without fixing yes counts, 4 settings, no pair crosses:', sorted({cost(R) for R in I.combinations(B3, 4) if not any(cross(R))}))
