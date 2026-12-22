"""P8. My check of REVIEW_PAIR_WITNESSES with my own functions and fresh seeds. The reviewer's results were known to me, so forecasts here are only 'agrees' (.9 each).
a) F1, the missing control: is the CARRIED proof better than the proof of another problem, one fixed proof (equal weights), or none? Unrelated targets, and targets that are the source with every weight moved by at most 20, 50, 100% (log scale). Also 2 delta after the best common scale-free comparison is not attempted; 2 delta as is.
b) F2: distinct conflicts without self pairs; fewest rows that reproduce the loss of every two-read policy.
c) F6: a fair coin over which price is read. Lists 00, 01, 11.
d) F10: K+1 conflicts that prove F010's lower bound, exact fractions, all 2 <= K < n <= 14; every reader on the path of the worst input leaves one."""
import numpy as np, itertools, sys
from fractions import Fraction as Q
src = open('experiments/pairs/p6_certificate.py').read(); a = src.index('import numpy'); b = src.index("for n, g in ((3, 3)"); exec(src[a:b]); r = np.random.default_rng(20262); part = sys.argv[1]
if part == 'a':
    n, g = 4, 4; POL = policies(n, g); G = grid(n, g); fixed = proof(task(G, g, np.ones(n)), g, POL)[3]
    for name, size in (('unrelated', None), ('moved by up to 20%', .2), ('up to 50%', .5), ('up to 100%', 1.)):
        R = []; old = None
        while len(R) < 150:
            lam = r.exponential(size=n) + .05; W, V, pol, B = proof(task(G, g, lam), g, POL)
            if B is None: continue
            if old is None: old = B; continue
            l2 = r.exponential(size=n) + .05 if size is None else lam * np.exp(r.uniform(-np.log1p(size), np.log1p(size), n)); T = task(G, g, l2); Wt, rt = table(T, g); up = value(T, *pol); sc = Wt.max(); R.append([up - solve(T, g)[0], up - Wt[B].min(), up - Wt[old].min(), up - Wt[fixed].min(), up, inversion(W, Wt, np.union1d(np.flatnonzero(W), rt)), 2 * abs(Wt - W).max()] / sc); old = B
        m = np.median(R, 0); say(f'a) {name}: median true excess {m[0]:.3f} | gap with own proof {m[1]:.3f}, foreign proof {m[2]:.3f}, fixed proof {m[3]:.3f}, no proof {m[4]:.3f} | inversion {m[5]:.3f} | 2 delta {m[6]:.3f}')
if part == 'b':
    n, g = 4, 5; T = task(grid(n, g), g, np.ones(n)); W, rows = table(T, g); P = (rows[:, None] // (g + 1) ** np.arange(n)) % (g + 1); w = W[rows]; self_ = (P < g).all(1); say(f'b) distinct rows {len(rows)}, of which a list with itself {self_.sum()}, real conflicts {(~self_).sum()}'); A = []
    for p, q in itertools.combinations(range(n), 2):
        for z in range(g):
            for y in range(g):
                ok = np.flatnonzero((np.isin(P[:, p], (z,))) & (P[:, q] == y))
                if len(ok) and w[ok].max() > 1e-12: A.append(np.isin(np.arange(len(w)), ok[w[ok] >= w[ok].max() - 1e-12]))
    m = milp(np.ones(len(w)), constraints=LinearConstraint(np.array(A, float), 1), integrality=np.ones(len(w)), bounds=Bounds(0, 1)); say(f'   transcripts of two reads with positive loss {len(A)}; fewest rows that reproduce every two-read loss {int(round(m.fun))}')
if part == 'c':
    from scipy.optimize import linprog
    X = [(0, 0), (0, 1), (1, 1)]; c = lambda x, t: (lambda v: v - v.min())(np.r_[0, np.cumsum([y - t for y in x])])
    def game(S, t):  # variables: insertion probabilities for each (coin, value seen, slot), then the worst mean loss
        idx = {(co, v): 3 * i for i, (co, v) in enumerate(itertools.product((0, 1), (0, 1)))}; A = []
        for x in S:
            row = np.zeros(13); row[12] = -1
            for co in (0, 1): row[idx[co, x[co]]:idx[co, x[co]] + 3] += c(x, t) / 2
            A.append(row)
        E_ = np.zeros((4, 13)); [E_.__setitem__((i, slice(3 * i, 3 * i + 3)), 1) for i in range(4)]; return linprog(np.r_[np.zeros(12), 1], A_ub=np.array(A), b_ub=np.zeros(len(S)), A_eq=E_, b_eq=np.ones(4), bounds=[(0, None)] * 12 + [(None, None)]).fun
    ts = np.linspace(0, 1, 101); say(f'c) coin over which price is read: three lists {max(game(X, t) for t in ts):.4f}, worst pair {max(game(S, t) for S in itertools.combinations(X, 2) for t in ts):.4f}')
if part == 'd':
    J = lambda k: 2 ** (k + 1) // 3 if k >= 0 else 0; assert [J(k) for k in range(-1, 7)] == [0, 0, 1, 2, 5, 10, 21, 42]   # my first version gave 1, 1, 3, 5: same steps, so the check passed for a WEAKER bound
    def pair(x, y, lam):   # best common slot, worst threshold, exact: break points of piecewise linear functions
        n = len(lam); f = lambda t: min(max(sum(lam[i] * max(z[i] - t, 0) for i in range(j)) + sum(lam[i] * max(t - z[i], 0) for i in range(j, n)) for z in (x, y)) for j in range(n + 1)); base = sorted({*x, *y, Q(0), Q(1)}); T = set(base)
        for u, v in zip(base, base[1:]):
            L = []
            for j in range(n + 1):
                for z in (x, y): val = lambda t: sum(lam[i] * max(z[i] - t, 0) for i in range(j)) + sum(lam[i] * max(t - z[i], 0) for i in range(j, n)); L.append((val(u), val(v)))
            for (p, q), (p2, q2) in itertools.combinations(set(L), 2):
                d = (q - p) - (q2 - p2)
                if d and 0 < (p2 - p) / d < 1: T.add(u + (v - u) * (p2 - p) / d)
        return max(map(f, T))
    ok = tot = 0; bad = 0; vals = {}
    for n in range(3, int(sys.argv[2]) + 1):
        for K in range(2, n):
            x = Q(1, 2 ** (n - K)); B = (1 - x) / (2 ** (K + 1) * (4 - 3 * x)); F = 1 / (1 / B + 8 * J(K - 3)); s = 8 * F; w = [Q(0)] + [s * J(min(k - 1, K)) for k in range(1, n + 1)]; lam = [Q(1, 2 ** (k + 1)) for k in range(1, n + 1)]; C = []
            for k in range(1, K + 1): lo, hi = w[1:], w[1:]; lo[k - 1], hi[k - 1] = w[k - 1], w[k + 1]; C.append((lo, hi))
            C.append((w[1:K + 1] + [w[K]] * (n - K), w[1:K + 1] + [Q(1)] * (n - K))); assert all(z == sorted(z) and 0 <= z[0] and z[-1] <= 1 for c2 in C for z in c2)
            vals[n, K] = F; e = 8 if K % 2 == 0 else 16; assert F == 3 * (1 - x) / (26 * 2 ** K - e - (20 * 2 ** K - e) * x);   # the paper's closed form
             tot += 1; ok += all(pair(*c2, lam) == F for c2 in C); W_ = w[1:]; bad += sum(not any(all(z[i] == W_[i] for z in c2 for i in S) for c2 in C) for S in itertools.combinations(range(n), K))
    say(f'd) {tot} cases 2 <= K < n <= {sys.argv[2]}: all K+1 conflicts weigh exactly F in {ok}; sets of K reads along the worst input that resolve all of them: {bad}'); say('   F(n,K) used, equal to the closed form of the paper: ' + ', '.join(f'({a},{b}) {v}' for (a, b), v in vals.items() if a <= 5)); say(f'   negative control, K+1 reads (1..K+1) resolve all: {all(any(z[i] != W_[i] for z in c2 for i in range(K + 1)) for c2 in C)}')
open(f'results/PAIRS/p8{part}.txt', 'w').write('\n'.join(out) + '\n')
