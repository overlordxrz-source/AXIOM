"""T1. Attack on AXIOM_transfer_correction.md. Written from the note's text; its checker was not opened. Forecasts:
a) Boolean example: counts, masks and depths as stated (.95).
b) grid counts 5,882/6,078, 6,024/6,024, 5,468 with 48 (.9); split 4,668 + 3 x 490 (.9); my exact conditions with H_s, H_t agree in every case (.97).
c) certificate L <= OPT <= loss <= U never violated (.98). Order: true excess <= gap with a carried proof <= U - L <= my inversion bound <= 2 delta, always (.95 each); so 'the smaller of U-L and 2 delta' is empty.
d) in their loose example (3,2,1)->(4,1,3) SOME carried proof closes the gap (.95), but not every smallest one (.8).
e) reconciliation: with weights moved by at most p, 2 delta is below the loss of the worst available reader in most cases for p <= 10% and in none for unrelated weights (.8); on the grid no transfer with delta > 0 has a small change even after the best common factor: least relative change over 25% (.7).
f) the split is not a property of the pair of problems: weights shaken by 1e-6 turn most 'some' into 'all' or 'none' (.85), and the reverse direction gives another class in a sizeable share (.8)."""
import numpy as np, itertools
from functools import lru_cache
out = []; say = lambda s: (out.append(s), print(s, flush=True))
# a) Boolean
def depth(P, N):
    P, N = frozenset(P), frozenset(N)
    @lru_cache(None)
    def d(P, N):
        if not P or not N: return 0
        return 1 + min(max(d(frozenset(x for x in P if x[i] == v), frozenset(x for x in N if x[i] == v)) for v in '01') for i in range(len(next(iter(P)))) if len({x[i] for x in P | N}) > 1)
    return d(P, N)
T = dict(A=(['0000', '0011'], ['0001', '0100', '0101', '1010']), B=(['0000', '0011'], ['0001', '0100', '0110', '1001']))
for k, (P, N) in T.items(): say(f"a) {k}: ones by position {[sum(int(x[i]) for x in P) for i in range(4)]} / {[sum(int(x[i]) for x in N) for i in range(4)]}; masks {sorted(''.join(str(int(a != b)) for a, b in zip(p, q)) for p in P for q in N)}; depth {depth(P, N)}; correlations between two positions among negatives {[sum(x[i] == x[j] == '1' for x in N) for i, j in itertools.combinations(range(4), 2)]}")
# grid
def world(n, g, K=2):
    X = np.array(list(itertools.combinations_with_replacement(range(g), n))); return X, X / (g - 1)
def trees(n, g):   # deterministic two-read trees
    return [(q, p) for q in range(n) for p in itertools.product([k for k in range(n) if k != q], repeat=g)]
def losses(a, lam, th):
    inc = lam * (a[:, None, :] - th[None, :, None]); c = np.concatenate([np.zeros((*inc.shape[:2], 1)), inc.cumsum(-1)], -1); return c - c.min(-1, keepdims=True)
def leafs(X, TR):   # cells of each tree as masks over all lists
    return [[sum(1 << i for i in range(len(X)) if X[i, q] == z and X[i, p[z]] == y) for z in range(X.max() + 1) for y in range(X.max() + 1)] for q, p in TR]
X, a = world(3, 3); TR = trees(3, 3); LE = leafs(X, TR); th = np.arange(9) / 8; WS = [np.array(w) / 16 for w in ((4, 2, 1), (1, 1, 1), (1, 2, 6))]; C = [losses(a, w, th) for w in WS]
memo = [{} for _ in WS]
def leaf(w, m):
    if m not in memo[w]: ix = [i for i in range(10) if m >> i & 1]; memo[w][m] = C[w][ix].max(0).min(-1).max() if ix else 0.
    return memo[w][m]
pat = {}; rows = []
for i in range(10):
    for j in range(i, 10): rows.append((i, j, tuple(int(x) if x == y else 9 for x, y in zip(X[i], X[j]))))
pats = sorted({r_[2] for r_ in rows}); pid = {p: k for k, p in enumerate(pats)}; PW = np.array([[leaf(w, 1 << i | 1 << j) for i, j, _ in rows] for w in range(3)]); PR = np.array([pid[r_[2]] for r_ in rows]); PM = np.array([1 << i | 1 << j for i, j, _ in rows]); can = np.array([sum(v != 9 for v in p) >= 2 for p in pats])
surv = np.array([[p[q] != 9 and p[s[p[q]]] != 9 for p in pats] for q, s in TR])
cnt = dict(tot=0, pos=0, vac=0, dpos=0, worst=0, spread=0, below=0, below0=0, zero=0, bad=0, attained=0, cond=0); split = {}; EPS = 1e-12
for sub in range(1, 1024):
    W = np.zeros((3, len(pats))); ins = (PM & sub) == PM
    for w in range(3): np.maximum.at(W[w], PR[ins], PW[w][ins])
    LT = np.array([[max(leaf(w, m & sub) for m in t) for t in LE] for w in range(3)]); V = LT.min(1); assert np.allclose(LT, np.where(surv[None], W[:, None], 0).max(-1))
    for s, t in itertools.permutations(range(3), 2):
        d = abs(W[s] - W[t]).max(); cnt['tot'] += 1; O = LT[s] <= V[s] + EPS; ok = LT[t][O] <= V[t] + EPS
        if W[t].max() > EPS: cnt['pos'] += 1; cnt['vac'] += 2 * d >= W[t].max() - EPS
        if d > EPS: cnt['dpos'] += 1; cnt['worst'] += 2 * d >= LT[t].max() - EPS
        sp = LT[t].max() - V[t]
        if sp > EPS: cnt['spread'] += 1; cnt['below'] += 2 * d < sp - EPS; cnt['below0'] += (2 * d < sp - EPS) and d <= EPS
        u = W[t][can & (W[s] <= V[s] + EPS)].max(initial=0); l = W[t][can & (W[s] >= V[s] - EPS)].min() if V[s] > EPS else 0; cnt['bad'] += l > V[t] + EPS or LT[t][O].max() > u + EPS; cnt['attained'] += abs(l - V[t]) < EPS and abs(u - LT[t][O].max()) < EPS
        cls = 'all' if ok.all() else 'some' if ok.any() else 'none'; Hs, Ht = W[s] > V[s] + EPS, W[t] > V[t] + EPS; hs, ht = (surv & Hs).any(1), (surv & Ht).any(1); mine = 'all' if not (ht & ~hs).any() else 'some' if (~hs & ~ht).any() else 'none'; cnt['cond'] += cls == mine
        if V[t] <= EPS: cnt['zero'] += 1
        else: split[(s, t, cls)] = split.get((s, t, cls), 0) + 1
say(f"b) transfers {cnt['tot']}; with positive largest target conflict {cnt['pos']}, 2 delta at least that {cnt['vac']}; delta > 0 in {cnt['dpos']}, 2 delta at least the loss of the WORST reader in {cnt['worst']}; readers differ in {cnt['spread']}, 2 delta below their spread in {cnt['below']}, of which delta = 0 in {cnt['below0']}")
say(f"   target optimum zero {cnt['zero']}; the rest by (source, target, class): {split}; my conditions agree in {cnt['cond']} of {cnt['tot']}")
say(f"c) grid: certificate violated {cnt['bad']}, both ends attained {cnt['attained']}")
rel = []
for s, t in itertools.combinations(range(3), 2):
    f = np.geomspace(.05, 20, 20001); rel.append(np.log(WS[t] / WS[s])); say(f"e) grid weights {np.round(WS[s] * 16)} and {np.round(WS[t] * 16)}: after the best common factor some weight still changes by a factor {np.exp((rel[-1].max() - rel[-1].min()) / 2):.2f}")
open('results/TRANSFER/t1.txt', 'w').write('\n'.join(out) + '\n')
