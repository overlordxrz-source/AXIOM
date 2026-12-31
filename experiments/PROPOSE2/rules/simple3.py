"""PROPOSE2, third hunt: untrained rules for the mended drawers (chosen on practice seeds 0-59, then run on 60-119; see results/PROPOSE2/rules/NOTE3.md). Use: bill_m(w, FOUND3[name]). simple3.py first last
All three take, again and again, the term with the highest SCORE = success x still open / work left.
  still open: how many terms contain an instance of this term and are not yet known equal to an earlier one (what a law about it could still explain)
  work left:  operations on assignments still to be paid to work the term and its parts out in full (m*m without z, m*m*m with z), + 1
  success:    (hits + 1) / (tries + 2) of a group of terms, so far in this world
A three-letter term waits for a SIGN: some other term, not known equal to it, is known to agree with it whenever two of the letters are put equal (all three ways). At three operations that other term must already lie in a drawer.
They look at w.cls, w.laws, w.depth, w.rep, w.N and their own past only."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mended import *
N_, SM, LM, ZM = len(MAIN), SIZE[MAIN], LET[MAIN], HASZ[MAIN]
def group(key): d = {}; return np.array([d.setdefault(key(t), len(d)) for t in MAIN])
def ops(t): return () if t < 3 else ops(L[t]) + ops(R[t]) + (int(OP[t]),)
def parts_(t): return set() if t < 3 else {int(t)} | parts_(L[t]) | parts_(R[t])
GROUP = {'pattern': group(lambda t: BARE[t]), 'operations': group(lambda t: (SIZE[t], tuple(sorted(ops(t))))),          # operations and brackets, letters forgotten; which operations, how often
         'left': group(lambda t: (SIZE[t], OP[t], BARE[L[t]] if t > 2 else -1)), 'right': group(lambda t: (SIZE[t], OP[t], BARE[R[t]] if t > 2 else -1))}          # top operation with the pattern of the left (right) half
KIDS = np.full((N_, 3), -1)
for i, t in enumerate(MAIN): p = sorted(parts_(t)); KIDS[i, :len(p)] = p
def reach():                                               # for every term of MAIN: all terms that contain an instance of it
    up = [[] for _ in range(T)]
    for t in range(3, T):
        for a in {int(L[t]), int(R[t])}: up[a].append(t)
    out = []
    for t in MAIN:
        seen = set(instances(t, t)[0].tolist()); todo = list(seen)
        while todo:
            for p in up[todo.pop()]:
                if p not in seen: seen.add(p); todo.append(p)
        out.append(sorted(seen))
    return np.concatenate(out).astype(int), np.cumsum([0] + [len(x) for x in out[:-1]])
REACH, AT = reach()
def best(groups, drawers=False, dry=None, far=None):
    """groups: success = product of their rates; drawers: also times (1 + number of drawers that agree with the term once y is put equal to x), root of it all.
    dry = (n, k): when the last n tries of three operations gave at most k hits, one-letter terms of three operations go first. far: factor for terms with z and three operations; None = after all others"""
    def order(w, r):
        full = np.where(ZM, w.N, round(w.N ** (1 / 3)) ** 2); z = r.random(N_); done, hit = np.zeros(N_, bool), np.zeros(N_); past = []; nl = -1; far3 = ZM & (SM == 3); one3 = (LM == 1) & (SM == 3)
        while True:
            c = w.cls; rep = np.array(sorted(w.rep), int); f = c[FORMS]; key = (f[0] * T + f[1]) * T + f[2]
            if len(w.laws) != nl:
                nl = len(w.laws); open_ = np.add.reduceat((c == np.arange(T))[REACH] * 1., AT); seen = np.zeros(T, bool); seen[c[rep]] = True; new = ~seen[c[MAIN]]
                o = np.lexsort((c, key)); k, cc = key[o], c[o]; g = np.cumsum(np.r_[True, k[1:] != k[:-1]]) - 1; two = np.bincount(g, weights=np.r_[False, (cc[1:] != cc[:-1]) & (k[1:] == k[:-1])]) > 0; sign = np.zeros(T, bool); sign[o] = two[g]; sign = sign[MAIN]
            live = new & ~done
            if not live.any(): return
            left = 1. + sum(np.where(KIDS[:, j] >= 0, np.maximum(full - w.depth[KIDS[:, j]], 0), 0) for j in range(3)); s = np.ones(N_)
            for n in groups: g = GROUP[n]; s = s * ((np.bincount(g, weights=hit) + 1) / (np.bincount(g, weights=done) + 2))[g]
            if drawers: s = np.sqrt(s * (1 + np.bincount(f[2][rep], minlength=T)[f[2][MAIN]]))
            v = s * open_ / left; sure = np.isin(key[MAIN], key[rep])
            if far: v = np.where(far3, v * (far * sure + 1e-6), v)
            else: v = v - 1e6 * far3 * (2 - sure)
            if dry: l = [i for i in past if SM[i] == 3][-dry[0]:]; v = v + 1e3 * one3 * (len(l) == dry[0] and hit[l].sum() <= dry[1])
            v = np.where(live, v - 1e9 * (ZM & ~sign), -np.inf); i = int(np.lexsort((z, v))[-1]); k = len(w.laws); past.append(i); yield int(MAIN[i]); done[i] = True; hit[i] = len(w.laws) > k
    return order
FOUND3 = {'plain: pattern success x still open / work': best(['pattern']),          # Take the term with the most (success of its pattern) x (still open) per work left. Three-letter terms wait for the sign, those of three operations until nothing else is left.
          'plain + dry spell': best(['pattern'], dry=(20, 2), far=.2),          # The same, but one-letter terms of three operations go first while the last 20 tries of three operations gave at most 2 hits, and three-letter ones of three operations may come at a fifth of their score once they have the sign.
          'halves, operations, drawers + dry spell': best(['operations', 'left', 'right'], True, (20, 2), .2)}          # As before with success = root of (success of its operations x of its left half x of its right half x drawers that agree with it once y = x).
S_ = RM['queue, success x deepest parts']
def one_(s): w = Mended(s); return [bill_m(w, S_)] + [bill_m(w, f) for f in FOUND3.values()]
if __name__ == '__main__':
    a, b = map(int, sys.argv[1:3]); assert 0 <= a < b <= 120, 'practice worlds only'
    with Pool(6) as P: B = np.array(P.map(one_, range(a, b), 1), float)
    r = np.random.default_rng(0).integers(0, len(B), (4000, len(B)))
    for i, k in enumerate(FOUND3): d = B[r, i + 1].sum(1) / B[r, 0].sum(1); print(f'{k:<46} {B[:, i + 1].sum() / B[:, 0].sum():.3f} [{np.quantile(d, .025):.3f}, {np.quantile(d, .975):.3f}] of S, seeds {a}-{b - 1}; typical world {np.exp(np.log(B[:, i + 1] / B[:, 0]).mean()):.3f}; not finished {np.isinf(B[:, i + 1]).sum()}')
    if len(sys.argv) > 3: np.save(sys.argv[3], B)
