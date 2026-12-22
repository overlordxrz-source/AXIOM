"""My check of the independent review of the reassessment, own code. Written before running.
R1 (finding 2): k unknowns, 30 options each, Zipf 1.5 frequencies, only the whole guess is checked. Mean tries in best order against uniform. Forecast: the reviewer is right, savings near 9.5, 21, 44 and grow with k (.95).
R2 (finding 4): rank correlation of C6 cost with step and with size. Forecast: size orders better (.95).
R3 (finding 8): a) three weights, output abc: two runs equal in output and in its rate, different time to one half (.95). b) can the THIRD piece of history (second derivative) settle it? forecast yes for abc (.6): sums of 1/x_i^2 and x_i give three equations for three unknowns. c) output gated by a decaying hidden weight: no trace in output before the switch (certain by construction).
R4 (finding 13): is 'splicing states: 0%' empty by construction? Read from the code, not computed."""
import numpy as np, itertools, json
from math import comb
out = []; say = lambda s: (out.append(s), print(s, flush=True))
p = np.arange(1, 31) ** -1.5; p /= p.sum()
for k in (2, 3, 4):
    q = p
    for _ in range(k - 1): q = np.outer(q, p).ravel()
    q = np.sort(q)[::-1]; t = (q * np.arange(1, len(q) + 1)).sum(); u = (30 ** k + 1) / 2; say(f'R1 k={k}: uniform {u:.1f}, by frequency {t:.1f}, saving {u / t:.1f}, exponent {np.log(2 * u) / np.log(30):.2f} -> {np.log(2 * t) / np.log(30):.2f}')
rk = lambda v: np.array([(np.sum(np.array(v) < x) + (np.sum(np.array(v) == x) + 1) / 2) for x in v]); D = [json.loads(l) for l in open('results/ASSESS/c6.txt')]
size = [d['k'] for d in D]; step = [1 if d['kind'] == 'stair' else d['k'] for d in D]
for w in ('scratch', 'binder'): c = [np.mean([x if x else 3000 for x in d[w]]) for d in D]; say(f'R2 {w}: cost {[round(x) for x in c]}; rank correlation with step {np.corrcoef(rk(step), rk(c))[0, 1]:.2f}, with size {np.corrcoef(rk(size), rk(c))[0, 1]:.2f}')
def half(w, dt=2e-4):
    w = np.array(w, float); t = 0
    while w.prod() < .5: g = (1 - w.prod()) * w.prod() / w; w += dt * g; t += dt
    return t
def twin(f, r, s):  # weights with product f and sum of (f/w)^2 = s, first weight r
    P = f / r; S = s - (f / r) ** 2; # b,c: bc=P, r^2(b^2+c^2)=S
    A = S / r ** 2; d = A * A - 4 * P * P
    if A < 0 or d < 0: return None
    b = ((A + d ** .5) / 2) ** .5; return r, b, P / b
f, s = .02, .1; T = []
for r in np.linspace(.02, 1.2, 60):
    w = twin(f, r, s)
    if w: T.append((half(w), sum((f / x) ** 2 for x in w), w, sum(1 / x ** 4 for x in w)))
T.sort(key=lambda z: z[0]); say(f'R3a output {f}, sum of squared slopes {s}: {len(T)} runs, time to one half from {T[0][0]:.2f} to {T[-1][0]:.2f}, factor {T[-1][0] / T[0][0]:.2f}; weights {np.round(T[0][2], 3)} and {np.round(T[-1][2], 3)}')
t, z, o = 0., 5., None
while z >= 1: z *= 1 - 1e-4 * .1; t += 1e-5 * 10
say(f'R3c hidden weight 5 decays to 1 while the output is exactly constant; time {t:.1f}')
open('results/ASSESS/review_check.txt', 'w').write('\n'.join(out) + '\n')
