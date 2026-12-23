"""R5. Is the limit of the one-read value 1/24 (my conjecture)? The reviewer says no: exact certificate above 1/24 at n = 14. Own check: solve for the ADVERSARY, round its strategy to fractions, evaluate exactly in fractions against every reader.
Model I: adversary draws (q, t): prices are q zeros then n-q ones, threshold t. Reader reads position i, then picks a slot knowing t and the price read. Upper side: reader's mixture (floating point) against many thresholds.
Control: with my old nine thresholds the same program must stay below 1/24."""
import numpy as np; from fractions import Fraction as F; from scipy.optimize import linprog; from scipy.sparse import lil_matrix
def cost(n, q, t, j):   # slot j: positions below j treated as below the threshold
    one = F(1); return sum((F(1, 2 ** (i + 2)) * (max((one if i >= q else 0) - t, 0) if i < j else max(t - (one if i >= q else 0), 0)) for i in range(n)), F(0))
def adversary(n, ts):
    C = [[[cost(n, q, t, j) for j in range(n + 1)] for t in ts] for q in range(n + 1)]; c = np.array([[[float(x) for x in r] for r in s] for s in C]); T = len(ts); ny = (n + 1) * T; U = lambda i, k, v: ny + (i * T + k) * 2 + v; N = ny + n * T * 2 + 1; rows = []; A = lil_matrix((n * T * 2 * (n + 1) + n, N)); r = 0
    for i in range(n):
        for k in range(T):
            for v in (0, 1):
                for j in range(n + 1):
                    A[r, U(i, k, v)] = 1
                    for q in range(n + 1):
                        if (i >= q) == bool(v): A[r, q * T + k] = -c[q, k, j]
                    r += 1
        A[r, N - 1] = 1
        for k in range(T):
            for v in (0, 1): A[r, U(i, k, v)] = -1
        r += 1
    E = lil_matrix((1, N)); E[0, :ny] = 1; z = np.zeros(N); z[-1] = -1; o = linprog(z, A_ub=A.tocsr(), b_ub=np.zeros(r), A_eq=E.tocsr(), b_eq=[1], bounds=(0, None), method='highs'); assert o.status == 0
    y = [F(max(0, x)).limit_denominator(10 ** 9) if x > 1e-9 else F(0) for x in o.x[:ny]]; S = sum(y); y = [x / S for x in y]
    val = [sum((min(sum((y[q * T + k] * C[q][k][j] for q in range(n + 1) if (i >= q) == bool(v)), F(0)) for j in range(n + 1)) for k in range(T) for v in (0, 1)), F(0)) for i in range(n)]
    return -o.fun, min(val), {(q, str(ts[k])): round(float(y[q * T + k]), 4) for q in range(n + 1) for k in range(T) if y[q * T + k] > F(1, 1000)}
out = []; say = lambda s: (out.append(s), print(s, flush=True))
new = [F(467, 1000), F(123, 250), F(197, 400)]; old = [F(x, 100) for x in range(42, 59, 2)]
for n, ts, nm in ((13, old, 'old nine thresholds (control)'), (14, old, 'old nine thresholds (control)'), (12, new, 'new thresholds'), (14, new, 'new thresholds'), (16, new, 'new thresholds'), (20, new, 'new thresholds')):
    f, e, y = adversary(n, ts); say(f'n={n}, {nm}: program {f:.8f}; exact guarantee {float(e):.8f}; above 1/24 = {1 / 24:.8f}: {e > F(1, 24)}; adversary (zeros, threshold): {y}')
open('results/F010_RANDOM/r5.txt', 'w').write('\n'.join(out) + '\n')
