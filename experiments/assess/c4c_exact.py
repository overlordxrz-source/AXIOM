"""C4c. C4b's regressions on 20 runs are too weak to show what is exactly true (its forecasts for history and hidden state, over .95, missed at .83 and .88). Direct check of the derivation instead, no fitting:
from the output w and its rate of change alone, D^2 = (w' / (1 - w))^2 - 4 w^2, and the remaining time to 1/2 is the integral of dv / ((1 - v) sqrt(D^2 + 4 v^2)).
Forecast: the time computed from outputs only is within 1% of the true time in all 40 runs (.95), while runs looked at at the SAME output differ in remaining time by more than a factor 3 (.9)."""
import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(24); E, same = [], []
for i in range(40):
    a, b, h = 10 ** rng.uniform(-4, -2.2), np.exp(rng.uniform(np.log(1e-3), np.log(1.5))), 2e-4; W = [a * b]
    while W[-1] < .5: k = b * (1 - W[-1]), a * (1 - W[-1]); a2, b2 = a + h * k[0], b + h * k[1]; w2 = a2 * b2; a, b = a + h / 2 * (k[0] + b2 * (1 - w2)), b + h / 2 * (k[1] + a2 * (1 - w2)); W.append(a * b)
    W = np.array(W); T = lambda j: h * (len(W) - 1 - j); j = max(1, int(np.argmax(W >= .02))); r = (W[j + 1] - W[j - 1]) / (2 * h); D2 = max(0., (r / (1 - W[j])) ** 2 - 4 * W[j] ** 2)
    p = quad(lambda v: 1 / ((1 - v) * (D2 + 4 * v * v) ** .5), W[j], .5, limit=200)[0]; E.append(abs(p / T(j) - 1)); same.append(T(j))
L = f'C4c: 40 runs, all looked at when the output is .02. True remaining time {min(same):.2f} to {max(same):.2f} (factor {max(same) / min(same):.1f}) although the present output is the same. Time computed from the output and its rate of change, nothing fitted: largest error {100 * max(E):.2f}%'
open('results/ASSESS/c4c.txt', 'w').write(L + '\n'); print(L)
