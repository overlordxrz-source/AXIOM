"""SWITCH1, step 3. For the two methods most often cheapest: does one influence, seen in advance, still name the winner as the race gets closer?
python judge.py TRAIN.npz [TEST.npz]      with one file: five-fold over files (practice)
D = log2(cost second / cost first). Rings of |D| end at .025 (1.7%), .05, .1, .2, .4, .8 (74%). Knowledge K = 2 x balanced accuracy - 1: 0 = a coin, 1 = always right.
Balance: K shrinks in step with |D| . Switch: K stays. Mixed: K drops below half but not to nothing.
Border: K stays, but only because this one influence is all there is: in close calls it sits at its own border (room = share of all questions whose value lies in the middle 80% of its values in the inner ring; under .2)."""
import sys, numpy as np
from multiprocessing import Pool
RINGS = [(0, .025), (.025, .05), (.05, .1), (.1, .2), (.2, .4), (.4, .8)]; B = 1000


def one_rule(x, s, w, bins=8):                             # one influence: the commoner winner in each of eight equal slices
    e = np.unique(np.quantile(x, np.linspace(0, 1, bins + 1)[1:-1])); b = np.searchsorted(e, x, 'right'); v = np.array([np.sum((w * s)[b == i]) for i in range(len(e) + 1)]); return lambda z: np.where(v[np.searchsorted(e, z, 'right')] >= 0, 1, -1)
def all_rule(X, d, w):                                     # all influences together: squares and products, ridge
    m, sd = X.mean(0), X.std(0) + 1e-9
    def F(Z): Z = np.clip((Z - m) / sd, -4, 4); k = Z.shape[1]; return np.column_stack([np.ones(len(Z)), Z] + [Z[:, i] * Z[:, j] for i in range(k) for j in range(i, k)])
    A = F(X); b = np.linalg.solve((A * w[:, None]).T @ A + 3 * np.eye(A.shape[1]), (A * w[:, None]).T @ d); return lambda Z: np.where(F(Z) @ b >= 0, 1, -1)
def bal(s): return np.where(s > 0, .5 / max(np.mean(s > 0), 1e-9), .5 / max(np.mean(s < 0), 1e-9))
def know(g, s): return np.mean([np.mean(g[s == v] == v) if (s == v).any() else .5 for v in (1, -1)]) * 2 - 1


def predict(X, d, f, Xt, ft, same):
    """for every ring: the guess of the best single influence and of all together, on files not trained on; the influence is chosen on training files only"""
    out = []; fold = lambda q: q % 5
    for lo, hi in RINGS:
        g1, ga, pick = np.zeros(len(Xt)), np.zeros(len(Xt)), []
        for k in range(5) if same else [None]:
            tr = (abs(d) <= hi) & (d != 0) & (fold(f) != k if same else True); te = fold(ft) == k if same else np.ones(len(Xt), bool); x, dd, ff, s = X[tr], d[tr], f[tr], np.sign(d[tr]); sc = []
            for j in range(X.shape[1]):
                h = np.zeros(len(s))
                for q in range(4): a, b = ff // 5 % 4 != q, ff // 5 % 4 == q; h[b] = one_rule(x[a, j], s[a], bal(s[a]))(x[b, j])
                sc.append(know(h, s))
            j = int(np.argmax(sc)); pick.append(j); g1[te] = one_rule(x[:, j], s, bal(s))(Xt[te, j]); ga[te] = all_rule(x, dd / hi, bal(s))(Xt[te])
        out.append((g1, ga, pick))
    return out


def measure(name, X, d, f, names, Xt=None, dt=None, ft=None, seed=1):
    same = Xt is None; rng = np.random.default_rng(seed)
    if same: Xt, dt, ft = X, d, f
    P = predict(X, d, f, Xt, ft, same); u, fi = np.unique(ft, return_inverse=True); s = np.sign(dt); W = rng.multinomial(len(u), np.ones(len(u)) / len(u), B); W = np.vstack([np.ones(len(u), int), W]); K = np.zeros((len(RINGS), 2, B + 1)); n = []
    for r, (lo, hi) in enumerate(RINGS):                   # right and all cases per file and side, so that files can be drawn again quickly
        m = (abs(dt) > lo) & (abs(dt) <= hi); n.append(int(m.sum()))
        for t in (0, 1): K[r, t] = np.mean([(W @ np.bincount(fi[m & (s == v)], P[r][t][m & (s == v)] == v, len(u))) / np.maximum(W @ np.bincount(fi[m & (s == v)], minlength=len(u)), 1) for v in (1, -1)], 0) * 2 - 1
    m = (abs(dt) <= .4) & (dt != 0); side = max(np.mean(dt[m] > 0), np.mean(dt[m] < 0)); q = lambda v: np.quantile(v[1:], [.025, .975]); k, inn, out, half = K[:, :, 0], q(K[0, 0]), q(K[-1, 0]), q(K[0, 0] - K[-1, 0] / 2)
    x = Xt[:, P[0][2][0]]; z = x[(abs(dt) <= RINGS[0][1]) & (dt != 0)]; a, b = np.quantile(z, [.1, .9]) if len(z) else (0, 0); room = np.mean((x >= a) & (x <= b))
    v = 'ONE-SIDED' if side > .7 else 'TOO FEW' if n[0] < 150 else 'NOT SEEN' if out[0] < .2 else ('SWITCH' if room >= .2 else 'BORDER') if half[0] > 0 else 'UNDECIDED' if half[1] >= 0 else 'MIXED' if inn[0] > .1 else 'BALANCE'
    return v, f'{name:<42} {v:<10} n {n} side {side:.2f}  room {room:.2f}\n      one influence ' + ' '.join(f'{x:+.2f}' for x in k[:, 0]) + f'  inner [{inn[0]:+.2f},{inn[1]:+.2f}]  inner-outer/2 [{half[0]:+.2f},{half[1]:+.2f}]  {names[P[0][2][0]]} .. {names[P[-1][2][0]]}\n      all together  ' + ' '.join(f'{x:+.2f}' for x in k[:, 1])


def top_pair(c): b = np.bincount(c.argmin(1), minlength=c.shape[1]); i, j = np.sort(np.argsort(-b)[:2]); return int(i), int(j)
def load(Z, p, ij=None):
    c, w, x, f, nm = (Z[p + '|' + s] for s in ('cost', 'ways', 'x', 'file', 'names')); i, j = ij or top_pair(c); return x, np.log2(np.maximum(c[:, j], 1) / np.maximum(c[:, i], 1)), f, list(nm), (i, j), f'{p}: {w[i]} / {w[j]}'
def made_up(kind, n, r):                                   # answers known: three equal influences; one that outweighs the rest; the same with the deciding one seen dimly
    f = np.repeat(np.arange(n // 8 + 1), 8)[:n]; X = r.normal(size=(n, 5)); s = np.sign(X[:, 0]); e = abs(r.normal(size=n))
    if kind == 'balance': d = .6 * (X[:, 0] + X[:, 1] + X[:, 2])
    elif kind == 'border': d = X[:, 0] + .005 * X[:, 1]
    elif kind == 'switch': d = s * e
    elif kind == 'dim switch': d = np.where(r.random(n) < .85, s, -s) * e
    elif kind == 'strong but balanced': d = X[:, 0] + .3 * X[:, 1] + .2 * X[:, 2]
    else: d = r.normal(size=n)
    return X, d, f, list('abcde')


def job(a):
    what, rest = a
    if what == 'made up': kind = rest; return what, *measure('made up: ' + kind, *made_up(kind, 30000, np.random.default_rng(1231)))
    p, ij, shuffle = rest; Z = np.load(sys.argv[1]); x, d, f, nm, ij, name = load(Z, p, ij); t = load(np.load(sys.argv[2]), p, ij)[:3] if len(sys.argv) > 2 else None; rng = np.random.default_rng(7)
    if shuffle: x = x[rng.permutation(len(x))]; t = t and (t[0][rng.permutation(len(t[0]))], *t[1:]); name = '   shuffled'
    return what, *measure(name, x, d, f, nm, *(t or ()))


if __name__ == '__main__':
    Z = np.load(sys.argv[1]); ps = list(dict.fromkeys(k.split('|')[0] for k in Z.files)); jobs = [('made up', k) for k in ('balance', 'strong but balanced', 'switch', 'dim switch', 'border', 'nothing')]
    for p in ps: jobs += [('main', (p, None, 0)), ('shuffled', (p, None, 1))]
    for p in ps:                                           # second list: every other pair whose close calls go both ways on the TRAINING files
        c = Z[p + '|cost']; m = top_pair(c)
        for i in range(c.shape[1]):
            for j in range(i + 1, c.shape[1]):
                d = load(Z, p, (i, j))[1]; q = (abs(d) <= .4) & (d != 0)
                if (i, j) != m and q.sum() > 1000 and max(np.mean(d[q] > 0), np.mean(d[q] < 0)) <= .7: jobs.append(('other pairs', (p, (i, j), 0)))
    n, last = {}, None
    with Pool(6) as P:
        for what, v, line in P.imap(job, jobs):
            if what != last and 'shuffled' not in (what, last): print('\n== ' + what)
            last = what; print(line, flush=True); n.setdefault(what, {}); n[what][v] = n[what].get(v, 0) + 1
    print('\n', n)
