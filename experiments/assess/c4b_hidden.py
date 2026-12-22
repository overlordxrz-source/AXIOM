"""C4b. C4 again without its leak: there the snapshot was taken at the first step past .02, and the overshoot is proportional to the speed, so the 'snapshot' secretly contained the history. (Forecast for the snapshot missed, +.72 against under .1.)
Now each run is looked at after a random share (10 to 90%) of its own waiting time, w exact; target = log remaining time to w = 1/2.
Added: the energy bound. Under gradient flow on an objective J, dJ/dt = -|speed|^2, so the hidden path length over a time T is at most sqrt(T * fall in J). Checked along every run.
Forecast: snapshot under .8 (.7), two-point history and hidden state over .95 (.9), history within .03 of hidden (.85); bound never violated (.99)."""
import numpy as np
rng = np.random.default_rng(14); n, R, viol, tight = 40, [], 0, []
for i in range(n):
    a, b, h = 10 ** rng.uniform(-4, -2.2), np.exp(rng.uniform(np.log(1e-3), np.log(1.5))), 1e-3; W, Ab, t = [a * b], [(a, b)], 0
    while W[-1] < .5: a, b = a + h * b * (1 - W[-1]), b + h * a * (1 - W[-1]); W.append(a * b); Ab.append((a, b))
    W, Ab = np.array(W), np.array(Ab); k = int(rng.uniform(.1, .9) * len(W)); k = max(k, 2); J = (1 - W) ** 2 / 2; path = np.linalg.norm(np.diff(Ab, axis=0), axis=1).sum(); bd = (h * (len(W) - 1) * (J[0] - J[-1])) ** .5; viol += path > bd * 1.002; tight.append(path / bd)
    R.append((np.log(h * (len(W) - 1 - k)), W[k], W[k] - W[k - 1], *Ab[k]))
R = np.array(R); y = R[:, 0]
def r2(F, reps=200):
    o = []
    for s in range(reps):
        p = np.random.default_rng(s).permutation(n); f, g = p[:20], p[20:]; m, sd = F[f].mean(0), F[f].std(0) + 1e-12
        def P(Z): Z = (Z - m) / sd; d = Z.shape[1]; return np.stack([np.ones(len(Z)), *Z.T] + [Z[:, i] * Z[:, j] for i in range(d) for j in range(i, d)], 1)
        A = P(F[f]); c = np.linalg.solve(A.T @ A + 1e-3 * np.eye(A.shape[1]), A.T @ y[f]); o.append(1 - ((P(F[g]) @ c - y[g]) ** 2).sum() / ((y[g] - y[f].mean()) ** 2).sum())
    return np.median(o)
lw = np.log(R[:, 1]); s = [r2(lw[:, None]), r2(np.stack([lw, np.log(R[:, 2])], 1)), r2(np.log(R[:, 3:5]))]
L = f'C4b: 40 runs, looked at after 10-90% of the wait. Held-out explained variance of the remaining time (20/20, median of 200 splits): output snapshot {s[0]:+.2f} | output and its last change {s[1]:+.2f} | hidden (a, b) {s[2]:+.2f}\nEnergy bound: violated in {viol} of {n} runs; hidden path is {min(tight):.2f} to {max(tight):.2f} of the bound'
open('results/ASSESS/c4b.txt', 'w').write(L + '\n'); print(L)
