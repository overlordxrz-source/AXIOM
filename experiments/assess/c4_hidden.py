"""C4. Can hidden state forecast a jump that outputs cannot? Smallest exact case, for the design of 'Before the Ding'. One weight product w = a*b learns the target 1 by gradient flow on (1 - ab)^2 / 2.
Derivation: D = a^2 - b^2 never changes, and dw/dt = (1 - w) sqrt(D^2 + 4 w^2). So two systems with the same w give the same answer to every question and yet jump at different times: the future is NOT a function of present outputs.
But dw/dt / (1 - w) = sqrt(D^2 + 4 w^2) reveals D^2: the recent PAST of the outputs contains the missing number.
Test in X13's form: 40 runs, fit on 20, score on 20, target = log time until w passes 1/2 (accuracy, a threshold, is flat until then). Rivals at the moment w first reaches .02: output snapshot; output now and one short step earlier; hidden (a, b).
Forecast: held-out explained variance under .1 for the snapshot, over .9 for the two-point history and for the hidden state (.95; it follows from the derivation, the run checks the algebra)."""
import numpy as np
rng = np.random.default_rng(4); n, R = 40, []
for i in range(n):
    b = np.exp(rng.uniform(np.log(1e-3), np.log(.6))); a = 10 ** rng.uniform(-4, -2.2); h, t, w0, T = 1e-3, 0., None, None; D0 = a * a - b * b; prev = a * b; rec = None
    while T is None:
        w = a * b; a, b = a + h * b * (1 - w), b + h * a * (1 - w); t += h; w2 = a * b
        if rec is None and w2 >= .02: rec = dict(t0=t, w=w2, w_prev=w, a=a, b=b)
        if w2 >= .5: T = t
    R.append((np.log(T - rec['t0']), rec['w'], rec['w_prev'], rec['a'], rec['b'], abs(a * a - b * b - D0)))
R = np.array(R); y = R[:, 0]; print('largest drift of the conserved number D:', R[:, 5].max())
def r2(F, reps=200):
    o = []
    for k in range(reps):
        p = np.random.default_rng(k).permutation(n); f, g = p[:20], p[20:]; m, s = F[f].mean(0), F[f].std(0) + 1e-12; P = lambda Z: np.concatenate([np.ones((len(Z), 1)), Z, Z ** 2], 1); A = P((F[f] - m) / s); c = np.linalg.solve(A.T @ A + 1e-3 * np.eye(A.shape[1]), A.T @ y[f]); o.append(1 - ((P((F[g] - m) / s) @ c - y[g]) ** 2).sum() / ((y[g] - y[f].mean()) ** 2).sum())
    return f'{np.median(o):+.2f}'
v = np.log(R[:, 1] - R[:, 2])
L = [f'C4: 40 runs, time to the jump {np.exp(y).min():.1f} to {np.exp(y).max():.1f}. Held-out explained variance (20/20, median of 200 splits): output snapshot {r2(R[:, 1:2])} | output now and one step earlier {r2(np.stack([R[:, 1], v], 1))} | hidden (a, b) {r2(np.log(R[:, 3:5]))}']
open('results/ASSESS/c4.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
