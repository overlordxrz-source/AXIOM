"""PROPOSE2, mended drawers. Same worlds, same price per step (one operation on one assignment = 1, one look = 1), but nothing is paid twice:
1. two terms without z are settled by the m*m assignments that show every pair (x, y) once; 2. a term worked out in one naming is worked out in all six (assignments come in whole families under renaming), so it is compared in all namings at once, also with itself.
mended.py first last"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rules'))
from simple import *; import simple; from room import greedy
NAMES = PM[0]                                              # NAMES[j, t]: term t in naming j
MAIN = np.flatnonzero(FIRST & ~OUT)                        # one term for each group of renamings
QMAIN = np.where(FIRST & ~OUT, QUEUE, 10 ** 6)
class Mended(Clean):
    def __init__(w, s):
        super().__init__(s); r = np.random.default_rng([8, s]); m = round(w.N ** (1 / 3)); X = w.V[:3].astype(int); key = (X[0] * m + X[1]) * m + X[2]; at = np.argsort(key); idx = lambda a, b, c: int(at[(a * m + b) * m + c]); done = np.zeros(w.N, bool); order, ends = [], []
        # first the assignments with z = x: every pair (x, y) once, (a, b) next to (b, a); then the rest in families under all renamings
        for q in r.permutation(m * m):
            a, b = q // m, q % m
            if a <= b:
                for u, v in {(a, b), (b, a)}: i = idx(u, v, u); order.append(i); done[i] = True
                ends.append(len(order))
        w.M = len(order)
        for q in r.permutation(w.N):
            f = [idx(*[X[p, q] for p in pp]) for pp in permutations(range(3))]; new = [i for i in dict.fromkeys(f) if not done[i]]
            if new: order += new; done[new] = True; ends.append(len(order))
        w.V = w.V[:, order]; e = np.array(ends); w.up = np.concatenate([[0], e[np.searchsorted(e, np.arange(1, w.N + 1))]])      # families are worked out whole
def sort_free(w, order, target=.95, note=None):
    reps = np.zeros(T, int); RV = np.zeros((T, w.N), np.int8); n = 0; w.seen = set(); have = w.known(); H = 25
    for t in order:
        if have >= target: return
        w.bill += 1; b0 = w.bill; hit = False
        if w.cls[t] in w.seen: continue
        two = not HASZ[t]; J = [j for j in range(6)] if not two else [0, 2]; forms = list(dict.fromkeys(int(NAMES[j, t]) for j in J)); need = 0; laws = []; dr = np.zeros(n, int)
        for f in forms:
            if f != t:                                     # with itself in another naming
                full = w.M if two and not HASZ[f] else w.N; x = w.V[f, :full] != w.V[t, :full]
                if x.any(): need = max(need, int(x.argmax()) + 1)
                else: need = max(need, full); laws.append((f, t))
            if n:
                x = RV[:n, :H] != w.V[f, :H]; a = x.any(1); d = x.argmax(1) + 1; s = np.flatnonzero(~a)
                if len(s): y_ = RV[s] != w.V[f]; full = np.where(~HASZ[reps[s]] & (not HASZ[f]), w.M, w.N); e = np.where(y_.any(1), y_.argmax(1) + 1, w.N); same = ~(y_ & (np.arange(w.N)[None] < full[:, None])).any(1); d[s] = np.where(same, full, e); laws += [(int(reps[i]), f) for i in s[same]]
                np.maximum(dr, d, out=dr)
        if n: need = max(need, int(dr.max()))
        w.compute(t, int(w.up[need]))
        for i in np.flatnonzero(dr > w.depth[reps[:n]]): w.compute(reps[i], int(w.up[dr[i]]))
        met = any(a in w.rep for a, _ in laws)
        for a, b in laws:
            if w.cls[a] != w.cls[b]: w.learn(a, b); hit = True
        new = w.known()
        if not met: reps[n] = t; RV[n] = w.V[t]; n += 1; w.rep.add(int(t))
        w.seen = set(w.cls[reps[:n]].tolist()) if hit else w.seen | {int(w.cls[t])}
        if note is not None: note(t, new - have, w.bill - b0)
        have = new
def bill_m(w, order, q=.95, note=None): w.reset(); w.rep = set(); o = order(w, np.random.default_rng([5, w.seed])) if callable(order) else order; sort_free(w, o, q, note); return w.bill if w.known() >= q - 1e-9 else np.inf
def rule_m(deepest=False, success=False):                  # the hunter's rules, one naming per term
    f = rule(deepest, success)
    def order(w, r):
        for t in f(w, r):
            if QMAIN[t] < 10 ** 6: yield t
    return order
RM = {'random within size, one naming': lambda w, r: sorted(MAIN, key=lambda t, z=r.random(T): (SIZE[t], z[t])), 'queue only': rule_m(), 'queue, deepest parts': rule_m(True), 'queue, success x deepest parts': rule_m(True, True)}
def hindsight(w, order):                                   # the same order without the terms that turned out to be of no use; and told the best laws
    log = []
    b = bill_m(w, order, note=lambda t, g, c: log.append((t, g, c))); good = {x for l in w.laws for x in l}; good |= {int(NAMES[j, t]) for t in good for j in range(6)}; hits = sum(c for t, g, c in log if g > 0); keep = [t for t, g, c in log if t in good]; return b, hits, bill_m(w, keep + [t for t, g, c in log if t not in good] + list(MAIN))
def one_m(s):
    w = Mended(s); c = Clean(s); out = [bill(c, RULES['random within size'])] + [bill_m(w, f) for f in RM.values()]; b, h, k = hindsight(w, RM['queue, success x deepest parts']); assert (w.true[w.cls] == w.true).all(); return out + [h, k]
if __name__ == '__main__':
    import time; t0 = time.time(); a, b = map(int, sys.argv[1:]); assert b <= 120
    with Pool(6) as P: B = np.array(P.map(one_m, range(a, b), 1), float)
    for i, n in enumerate(['random within size, old drawers', *RM, '   last rule: share for terms that gave something', '   last rule without its useless terms (hindsight)']): print(f'{n:<52} {B[:, i].sum() / B[:, 0].sum():.3f} of the first; {B[:, i].sum() / B[:, 4].sum():.3f} of the last rule; not finished {np.isinf(B[:, i]).sum()}')
    print(f'{time.time() - t0:.0f} s')
