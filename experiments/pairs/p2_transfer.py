"""P2. Attack on section 2 of the note (transfer of a question policy) and on 'can the table be compressed or found more cheaply than solving?'. Written before opening the note's checker.
World: sorted lists of n prices from a grid, arbitrary subsets, random position weights, two adaptive reads, threshold revealed afterwards (64 thresholds). Everything exact on that grid; trees of depth two are optimised completely.
My derivations, to be tested:
 (1) The table says no more than the loss at each possible transcript: leaf loss(p) = largest weight of a row consistent with p. So the transfer bound is ordinary perturbation of leaf losses and needs no pair formula. Forecast: equal always (.98).
 (2) Sharper and scale-free: the excess of a source-optimal tree on the target is at most the largest INVERSION, max W_t(s) - W_t(s') over rows with W_s(s) <= W_s(s') (absent rows and one empty row count as 0). Proof: let T be source-optimal, T' target-optimal, s the target-heaviest row surviving T, s' the source-heaviest row surviving T'. W_s(s) <= L_s(T) <= L_s(T') = W_s(s'), and L_t(T) - L_t(T') <= W_t(s) - W_t(s'). It never exceeds 2 delta, and it is 0 whenever the ORDER of weights agrees, however different their sizes. Forecast: never violated (.98); at most half of 2 delta in the median (.6).
 (3) Rows that are easier to separate and no heavier than another row can be dropped. Forecast: at n=4, five price levels, under 10% of all pairs remain (.5).
 (4) Using the table to choose among stored policies is no better than trying the policies themselves on the same few target lists. Forecast: direct trial at least as good at every sample size (.9); solving the sample outright at least as good as direct trial from half the lists on (.8)."""
import numpy as np, itertools
r = np.random.default_rng(11); out = []; say = lambda s: (out.append(s), print(s, flush=True)); TH = (np.arange(64) + .5) / 64
grid = lambda n, g: np.array(list(itertools.combinations_with_replacement(range(g), n)))
def task(X, g, lam):
    a = X / (g - 1); inc = lam * (a[:, None, :] - TH[None, :, None]); c = np.concatenate([np.zeros((*inc.shape[:2], 1)), inc.cumsum(-1)], -1); c -= c.min(-1, keepdims=True)
    return X, c, np.maximum(c[:, None], c[None]).min(-1).max(-1)
leaf = lambda c: c.max(0).min(-1).max() if len(c) else 0.
def solve(T, g):
    X, c, _ = T; n = X.shape[1]; best = None
    for q in range(n):
        v, p = 0., [0] * g
        for z in range(g):
            m = X[:, q] == z
            if not m.any(): p[z] = (q + 1) % n; continue
            o = [max(leaf(c[m & (X[:, k] == y)]) for y in range(g)) if k != q else np.inf for k in range(n)]; p[z] = int(np.argmin(o)); v = max(v, min(o))
        if best is None or v < best[0] - 1e-12: best = (v, q, p)
    return best
def value(T, q, p):
    X, c, _ = T; L = 0.; P = np.array(p)
    for z in np.unique(X[:, q]):
        m = X[:, q] == z; k = P[z]
        for y in np.unique(X[m, k]): L = max(L, leaf(c[m & (X[:, k] == y)]))
    return L
def table(T, g):
    X, _, d = T; N, n = X.shape; same = X[:, None] == X[None]; code = (np.where(same, X[:, None], g) * (g + 1) ** np.arange(n)).sum(-1).ravel(); W = np.zeros((g + 1) ** n); np.maximum.at(W, code, d.ravel()); return W, np.unique(code)
def inversion(Ws, Wt, rows):
    s, t = np.r_[Ws[rows], 0], np.r_[Wt[rows], 0]; o = np.argsort(s, kind='stable'); s, t = s[o], t[o]; suf = np.minimum.accumulate(t[::-1])[::-1]; first = np.searchsorted(s, s - 1e-12); return max(0., (t - suf[first]).max())
def draw(n, g, share):
    G = grid(n, g); k = max(4, int(share * len(G))); return task(G[np.sort(r.choice(len(G), k, False))], g, r.exponential(size=n) + .05)
n, g = 4, 4; w1 = 0
for _ in range(150):
    T = draw(n, g, r.uniform(.2, 1)); X, c, d = T; W, rows = table(T, g); pat = (rows[:, None] // (g + 1) ** np.arange(n)) % (g + 1); q, k = r.choice(n, 2, False)
    for z, y in itertools.product(range(g), repeat=2): m = (X[:, q] == z) & (X[:, k] == y); f = (pat[:, q] == z) & (pat[:, k] == y); w1 = max(w1, abs(leaf(c[m]) - (W[rows[f]].max() if f.any() else 0)))
say(f'(1) leaf loss against heaviest consistent row, 2,400 leaves: largest difference {w1:.1e}')
E_, D2, INV, SC = [], [], [], []
for i in range(1200):
    G = grid(n, g); A = task(G[np.sort(r.choice(len(G), r.integers(8, 36), False))], g, r.exponential(size=n) + .05); near = i % 2
    lam = r.exponential(size=n) + .05; B = task(A[0] if near else G[np.sort(r.choice(len(G), r.integers(8, 36), False))], g, lam)
    Wa, ra = table(A, g); Wb, rb = table(B, g); rows = np.union1d(ra, rb); _, q, p = solve(A, g); ex = value(B, q, p) - solve(B, g)[0]; E_.append(ex); D2.append(2 * abs(Wa - Wb)[rows].max()); INV.append(inversion(Wa, Wb, rows)); SC.append(Wb.max())
E_, D2, INV, SC = map(np.array, (E_, D2, INV, SC)); nr = np.arange(1200) % 2 == 1
say(f'(2) 1,200 source-target pairs: 2-delta violated {int((E_ > D2 + 1e-9).sum())}, inversion bound violated {int((E_ > INV + 1e-9).sum())}, inversion above 2-delta {int((INV > D2 + 1e-9).sum())}; median inversion / 2-delta {np.median(INV / D2):.2f}')
for nm, m in (('same lists, new weights', nr), ('other lists, new weights', ~nr)): say(f'    {nm}: source policy exactly optimal on target {np.mean(E_[m] < 1e-9):.0%}; median actual excess {np.median(E_[m] / SC[m]):.3f}, inversion bound {np.median(INV[m] / SC[m]):.2f}, 2-delta {np.median(D2[m] / SC[m]):.2f} (all as a share of the worst possible loss); bound below the worst possible loss: inversion {np.mean(INV[m] < SC[m] - 1e-9):.0%}, 2-delta {np.mean(D2[m] < SC[m] - 1e-9):.0%}')
for nn, gg in ((3, 3), (3, 5), (4, 3), (4, 5), (5, 4)):
    T = task(grid(nn, gg), gg, np.ones(nn)); W, rows = table(T, gg); w = W[rows]; P = (rows[:, None] // (gg + 1) ** np.arange(nn)) % (gg + 1); keep = 0; crit = 0; V = solve(T, gg)[0]
    for i in range(len(rows)):
        star = P[i] == gg; harder = ((P == P[i]) | star).all(1) & (w >= w[i] - 1e-12); harder[i] = False; tie = harder & (((P[i] == P) | (P == gg)).all(1)); e = not (harder & ~tie).any(); keep += e; crit += e and w[i] > V + 1e-9
    N = len(T[0]); say(f'(3) n={nn}, {gg} price levels: {N} lists, {N * (N + 1) // 2} pairs, {len(rows)} distinct rows, {keep} cannot be dropped, {crit} of them must be separated by every optimal two-read policy; possible transcripts of two reads {sum(len(np.unique(T[0][:, list(z)], axis=0)) for z in itertools.combinations(range(nn), 2))}')
lib = [draw(n, g, r.uniform(.3, 1)) for _ in range(40)]; LT = [table(T, g) for T in lib]; LP = [solve(T, g)[1:] for T in lib]; R = {m: [] for m in (3, 6, 12, 24)}
for _ in range(150):
    B = draw(n, g, 1.); opt = solve(B, g)[0]; ex = [value(B, *p) - opt for p in LP]; sc = B[2].max()
    for m in R:
        k = r.choice(len(B[0]), m, False); S = (B[0][k], B[1][k], B[2][np.ix_(k, k)]); Wt, rt = table(S, g); tr = [value(S, *p) for p in LP]; dl = [abs(Wa - Wt)[rt].max() for Wa, _ in LT]; iv = [inversion(Wa, Wt, rt) for Wa, _ in LT]; _, q, p = solve(S, g)
        pick = lambda v: np.mean([ex[j] for j in np.flatnonzero(np.array(v) <= min(v) + 1e-12)]); R[m].append([pick(tr), pick(dl), pick(iv), value(B, q, p) - opt, np.mean(ex), min(ex)]); R[m][-1] = [z / sc for z in R[m][-1]]
for m in R: a = np.array(R[m]).mean(0); say(f'(4) {m:2d} of 35 target lists seen, mean excess: try stored policies {a[0]:.4f} | nearest table {a[1]:.4f} | smallest inversion {a[2]:.4f} | solve the sample {a[3]:.4f} | random stored policy {a[4]:.4f} | best stored {a[5]:.4f}')
open('results/PAIRS/p2.txt', 'w').write('\n'.join(out) + '\n')
