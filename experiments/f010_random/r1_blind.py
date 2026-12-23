"""R1. Two prices (weights 1/4, 1/8), one read, random reads. My closed forms against a linear program that knows nothing of them
(all slots, interior prices, every threshold on a grid). Model I: list and threshold fixed before any draw. Model II: list fixed, threshold chosen after seeing which price was read.
Forecast (written before running): grid values approach the closed forms from below, gap under 1e-3 at 12 price levels (.9)."""
import numpy as np; from scipy.optimize import linprog, minimize_scalar; from scipy.sparse import coo_matrix
out = []; say = lambda s: (out.append(s), print(s, flush=True)); L = (.25, .125)
def F1(p, t): g = t * (1 - t); return max((p * (1 - t) / 8 + (1 - p) * t / 4) * g / (1 - t + t * t), p * g / 8, (1 - p) * g / 4)
T = np.linspace(.001, .999, 4001); V1 = lambda p: max(F1(p, t) for t in T)
r = minimize_scalar(V1, bounds=(.7, .9), method='bounded', options=dict(xatol=1e-10)); say(f'model I  closed form: p = {r.x:.6f}, value {r.fun:.7f} = 1/{1 / r.fun:.4f}; p/32 = {r.x / 32:.7f}')
def F2(p): A, B = np.sqrt(p / 8), np.sqrt((1 - p) / 4); return (A + B - np.sqrt(2 * A * B)) ** 2
s = minimize_scalar(F2, bounds=(.6, .95), method='bounded', options=dict(xatol=1e-12)); say(f'model II closed form: p = {s.x:.6f}, value {s.fun:.7f} = 1/{1 / s.fun:.4f}')
def lp(g, ts, model):
    a = [(i / g, j / g) for i in range(g + 1) for j in range(i, g + 1)]; lv = {i / g: i for i in range(g + 1)}; nt = len(ts); N = 2 + 2 * nt * (g + 1) * 3 + 1 + (2 * len(a) if model == 2 else 0)
    q = lambda i, k, v, j: 2 + ((i * nt + k) * (g + 1) + v) * 3 + j; Z = 2 + 2 * nt * (g + 1) * 3; S = lambda i, m: Z + 1 + 2 * m + i
    R, C, D, b = [], [], [], []; row = 0; Re, Ce, De, be = [0, 0], [0, 1], [1., 1.], [1.]; re = 1
    for i in (0, 1):
        for k in range(nt):
            for v in range(g + 1): Re += [re] * 4; Ce += [q(i, k, v, j) for j in range(3)] + [i]; De += [1., 1., 1., -1.]; be.append(0.); re += 1
    cost = lambda x, t, j: sum(L[i] * (max(x[i] - t, 0) if i < j else max(t - x[i], 0)) for i in (0, 1))
    for m, x in enumerate(a):
        for k, t in enumerate(ts):
            c = [cost(x, t, j) for j in range(3)]
            if model == 1:
                for i in (0, 1): R += [row] * 3; C += [q(i, k, lv[x[i]], j) for j in range(3)]; D += c
                R.append(row); C.append(Z); D.append(-1.); b.append(0.); row += 1
            else:
                for i in (0, 1): R += [row] * 4; C += [q(i, k, lv[x[i]], j) for j in range(3)] + [S(i, m)]; D += c + [-1.]; b.append(0.); row += 1
        if model == 2: R += [row] * 3; C += [S(0, m), S(1, m), Z]; D += [1., 1., -1.]; b.append(0.); row += 1
    o = np.zeros(N); o[Z] = 1; z = linprog(o, A_ub=coo_matrix((D, (R, C)), shape=(row, N)).tocsr(), b_ub=b, A_eq=coo_matrix((De, (Re, Ce)), shape=(re, N)).tocsr(), b_eq=be, bounds=(0, None), method='highs'); assert z.status == 0; return z.fun, z.x[0]
for g, nt in ((1, 41), (4, 41), (8, 41), (1, 201)):
    ts = np.linspace(0, 1, nt + 2)[1:-1]
    for m in (1, 2): v, p = lp(g, ts, m); say(f'linear program, {g + 1} price levels, {nt} thresholds, model {"I" * m}: value {v:.7f}, p = {p:.4f}')
open('results/F010_RANDOM/r1.txt', 'w').write('\n'.join(out) + '\n')
