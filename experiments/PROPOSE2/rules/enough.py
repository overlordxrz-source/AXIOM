"""No order but another way to look, at the same price (one operation on one assignment = 1): two terms without z are settled by m*m assignments that show every pair (x, y) once; clean.bill makes them pay all m*m*m.
Also: what the bill consists of. python enough.py first last (practice worlds only)"""
from simple import *
class Zed(Clean):                                          # the same worlds; the first m*m assignments show every (x, y) once, z at random
    def __init__(w, s):
        super().__init__(s); m = round(w.N ** (1 / 3)); r = np.random.default_rng([6, s]); k = w.V[0].astype(int) * m + w.V[1]
        a = np.array([r.choice(np.flatnonzero(k == q)) for q in r.permutation(m * m)]); w.V = w.V[:, np.concatenate([a, r.permutation(np.setdiff1d(np.arange(w.N), a))])]; w.M = m * m
def sort_enough(w, order, target=.95, short=True):         # sort_terms, line by line, but for the length of a full proof
    reps = np.zeros(T, int); RV = np.zeros((T, w.N), np.int8); n = 0; w.seen = set(); have = w.known()
    for t in order:
        if have >= target: return
        w.bill += 1
        if w.cls[t] in w.seen: continue
        hit = False
        if n:
            x = RV[:n] != w.V[t]; a = x.any(1); full = np.where(~HASZ[t] & ~HASZ[reps[:n]] & short, w.M, w.N); d = np.where(a, x.argmax(1) + 1, full); w.compute(t, int(d.max()))
            for i in np.flatnonzero(d > w.depth[reps[:n]]): w.compute(reps[i], int(d[i]))
            if not a.all(): hit = True; w.learn(reps[np.flatnonzero(~a)[0]], t); w.seen = set(w.cls[reps[:n]].tolist()); have = w.known()
        if hit: continue
        reps[n] = t; RV[n] = w.V[t]; n += 1; w.seen.add(int(w.cls[t]))
def one(s):
    w = Clean(s); R0 = RULES['random within size']; out = [bill(w, R0)]; parts = []
    for f in (R0, FOUND['queue, deepest parts, sure ones jump']):
        w.reset(); rec = []; sort_terms(w, f(w, np.random.default_rng([5, s])), .95, lambda t, g, b: rec.append((g > 0, b, SIZE[t], w.N))); a = np.array(rec, float); h = a[:, 0] > 0; own = 0
        big = a[:, 2] == 3; parts += [a[h, 1].sum(), a[~h, 1].sum(), w.bill - a[:, 1].sum(), h.sum(), (~h).sum(), a[h & big, 1].sum(), a[~h & big, 1].sum(), w.bill, w.depth[(SIZE > 0) & (SIZE < 3)].sum()]
    z = Zed(s)
    for f in (R0, *FOUND.values()):
        for short in (False, True): z.reset(); sort_enough(z, f(z, np.random.default_rng([5, s])), .95, short); out.append(z.bill if z.known() >= .95 - 1e-9 else np.inf)
    return out + parts
if __name__ == '__main__':
    a, b = map(int, sys.argv[1:]); assert 0 <= a < b <= 120
    with Pool(6) as P: B = np.array(P.map(one, range(a, b), 1), float)
    r = np.random.default_rng(0).integers(0, len(B), (4000, len(B))); print('seeds', a, 'to', b - 1)
    for i, n in enumerate(['random within size', *FOUND]):
        for j, how in ((1, 'full proof on all assignments'), (2, 'enough assignments')): k = 2 * i + j; d = B[r, k].sum(1) / B[r, 0].sum(1); print(f'{n:<40}{how:<30} {B[:, k].sum() / B[:, 0].sum():.3f} [{np.quantile(d, .025):.3f}, {np.quantile(d, .975):.3f}] of random (clean.bill)')
    for q, n in enumerate(('random within size', 'queue, deepest parts, sure ones jump')):
        p = B[:, 9 + 9 * q:18 + 9 * q].sum(0); print(f'{n}: bill {p[7] / 1e6:.3f} million: hits {p[0] / p[7]:.2f} ({int(p[3])}, {p[0] / p[3]:.0f} each), misses {p[1] / p[7]:.2f} ({int(p[4])}, {p[1] / p[4]:.0f} each), looks {p[2] / p[7]:.3f}; size-3 hits {p[5] / p[7]:.2f}, size-3 misses {p[6] / p[7]:.2f}; spent on terms of one or two operations (parts and candidates) {p[8] / p[7]:.2f}')
