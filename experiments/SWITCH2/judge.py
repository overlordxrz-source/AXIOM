"""SWITCH2, step 2. Does one influence, seen in advance, still name the winner as the race gets closer? Both ways of counting must agree.
python judge.py                made-up problems only (answers known)
python judge.py DATA.npz       learned on the practice half of the files, judged on the test half
K = 2 x balanced accuracy - 1 of the best single influence, per ring of |log2 cost ratio|. Races decided by 10 steps or fewer are left out.
SWITCH needs both calls right: when the influence says 'first' and when it says 'second', each right in over .7 of the cases (lower 95% limit), within 1.7% and also from 1.7 to 7%."""
import os, sys, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'SWITCH1'))
import judge as J1
J1.RINGS = RINGS = [(0, .025), (.025, .1), (.1, .2), (.2, .4), (.4, .8)]; B, HAIR, MIN = 1000, 10, 100


def verdict(name, X, c, f, Xt, ct, ft, names, seed=1):
    ok = lambda c: abs(c[:, 0] - c[:, 1]) > HAIR; lg = lambda c: np.log2(c[:, 1] / c[:, 0]); a, b = ok(c), ok(ct); X, d, f, Xt, dt, ft = X[a], lg(c[a]), f[a], Xt[b], lg(ct[b]), ft[b]
    near = lambda d: (abs(d) <= .4).sum(); inner = lambda d: (abs(d) <= .025).sum()
    m = abs(dt) <= .4; side = max(np.mean(dt[m] > 0), np.mean(dt[m] < 0)) if m.any() else 1.
    n = [int(((abs(dt) > lo) & (abs(dt) <= hi)).sum()) for lo, hi in RINGS]; head = f'n {n} side {side:.2f}'
    if min(inner(d), n[0]) < MIN: return 'TOO FEW', f'{name:<40} TOO FEW    {head}'
    if side > .7: return 'ONE-SIDED', f'{name:<40} ONE-SIDED  {head}'
    P = J1.predict(X, d, f, Xt, ft, False); u, fi = np.unique(ft, return_inverse=True); s = np.sign(dt); W = np.vstack([np.ones(len(u), int), np.random.default_rng(seed).multinomial(len(u), np.ones(len(u)) / len(u), B)])
    share = lambda m, g, v: (W @ np.bincount(fi[m], g[m] == v, len(u))) / np.maximum(W @ np.bincount(fi[m], minlength=len(u)), 1)
    K, call = np.zeros((len(RINGS), 2, B + 1)), np.zeros((2, 2, B + 1))
    for r, (lo, hi) in enumerate(RINGS):
        m = (abs(dt) > lo) & (abs(dt) <= hi)
        for t in (0, 1): K[r, t] = np.mean([share(m & (s == v), P[r][t], v) for v in (1, -1)], 0) * 2 - 1
        if r < 2: call[r] = [share(m & (P[r][0] == v), s, v) for v in (1, -1)]
    q = lambda v: np.quantile(v[1:], [.025, .975]); inn, out, half = q(K[0, 0]), q(K[-1, 0]), q(K[0, 0] - K[-1, 0] / 2); low = min(q(call[r, v])[0] for r in (0, 1) for v in (0, 1))
    x = Xt[:, P[0][2][0]]; lo, hi = np.quantile(x[abs(dt) <= .025], [.1, .9]); room = np.mean((x >= lo) & (x <= hi))
    v = ('SWITCH' if room >= .2 else 'BORDER') if low > .7 else 'NOT SEEN' if out[0] < .2 else 'BALANCE' if half[1] < 0 and inn[0] <= .1 else 'UNCLEAR'
    k = K[:, :, 0]; return v, f'{name:<40} {v:<10} {head} room {room:.2f}\n      one influence ' + ' '.join(f'{x:+.2f}' for x in k[:, 0]) + f'  inner [{inn[0]:+.2f},{inn[1]:+.2f}] inner-outer/2 [{half[0]:+.2f},{half[1]:+.2f}] calls ' + ' '.join(f'{x:.2f}' for x in call[:, :, 0].ravel()) + f' lowest limit {low:.2f}  {names[P[0][2][0]]} .. {names[P[-1][2][0]]}\n      all together  ' + ' '.join(f'{x:+.2f}' for x in k[:, 1])


MADE = {'balance': 'BALANCE', 'strong but balanced': 'BALANCE', 'one way never wins in a quarter': 'not SWITCH', '3% ties by a few steps': 'BALANCE', '3% ties within 1.7%': 'not SWITCH', 'switch': 'SWITCH', 'switch, nine in ten': 'SWITCH', 'border': 'BORDER', 'nothing': 'NOT SEEN'}
def made_up(kind, r, n=48000):
    f = np.repeat(np.arange(n // 30), 30); X = r.normal(size=(n, 5)); s = np.sign(X[:, 0]); e = abs(r.normal(size=n)); d = .6 * (X[:, 0] + X[:, 1] + X[:, 2]); base = np.exp(r.normal(8, 1, n)); lump = r.random(n) < .03
    if kind == 'strong but balanced': d = X[:, 0] + .3 * X[:, 1] + .2 * X[:, 2]
    elif kind.startswith('one way'): q = X[:, 4] > .674; d = np.where(q, abs(d), d - .3)
    elif kind.startswith('3% ties within'): d = np.where(lump, np.sign(X[:, 4]) * r.random(n) * .025, d)
    elif kind == 'switch': d = s * e
    elif kind == 'switch, nine in ten': d = np.where(r.random(n) < .9, s, -s) * e
    elif kind == 'border': d = X[:, 0] + .003 * X[:, 1]
    elif kind == 'nothing': d = r.normal(size=n)
    c = np.column_stack([base, base * 2 ** d])
    if kind == '3% ties by a few steps': c[lump, 1] = base[lump] + np.sign(X[lump, 4]) * r.integers(1, 11, lump.sum())
    return X, c, f


def job(a):
    what, p, way, shuffle = a; r = np.random.default_rng(1231)
    if what == 'made up': X, c, f = made_up(p, r); h = f % 2 == 0; v, line = verdict(p, X[h], c[h], f[h], X[~h], c[~h], f[~h], list('abcde')); return what, p, v, line
    Z = np.load(sys.argv[1]); x, c, f, h, nm = (Z[p + '|' + s] for s in ('x', 'cost', 'file', 'half', 'names')); c = c[:, 2 * way:2 * way + 2]; h = h == 0
    if shuffle: x = x.copy(); x[h] = x[h][r.permutation(h.sum())]; x[~h] = x[~h][r.permutation((~h).sum())]
    v, line = verdict(f'{p}, count {"AB"[way]}' + (' SHUFFLED' if shuffle else ''), x[h], c[h], f[h], x[~h], c[~h], f[~h], list(nm)); return what, p, v, line


if __name__ == '__main__':
    jobs = [('made up', k, 0, 0) for k in MADE]; ps = []
    if len(sys.argv) > 1: ps = list(dict.fromkeys(k.split('|')[0] for k in np.load(sys.argv[1]).files)); jobs += [('real', p, w, 0) for p in ps for w in (0, 1)] + [('shuffled', p, w, 1) for p in ps for w in (0, 1)]
    got, last, gate = {}, None, True
    with Pool(6) as P:
        for what, p, v, line in P.imap(job, jobs):
            if what != last: print('\n== ' + what); last = what
            print(line, flush=True); got.setdefault((what, p), []).append(v)
            if what == 'made up': good = v != 'SWITCH' if MADE[p] == 'not SWITCH' else v == MADE[p]
            else: good = what == 'real' or v in ('NOT SEEN', 'ONE-SIDED', 'TOO FEW')
            if not good: gate = False; print('      ^^ GATE FAILED')
    print('\ngates', 'passed' if gate else 'FAILED')
    if ps:
        final = {p: got['real', p][0] if len(set(got['real', p])) == 1 else 'DEPENDS ON THE COUNT ' + '/'.join(got['real', p]) for p in ps}; use = {p: v for p, v in final.items() if not set(got['real', p]) & {'ONE-SIDED', 'TOO FEW'}}
        for p, v in final.items(): print(f'  {p:<20} {v}')
        n, s, b = len(use), sum(v == 'SWITCH' for v in use.values()), sum(v == 'BALANCE' for v in use.values()); print(f'usable {n}, SWITCH {s}, BALANCE {b}:', 'too few problems' if n < 5 else 'one influence usually decides' if s > n / 2 else 'balance is usual' if b > n / 2 else 'neither is the rule')
