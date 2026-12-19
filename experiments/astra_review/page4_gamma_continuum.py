"""Continuum check of Gamma = 65/63 (n=4, K=2, original weights), independent of Astra's formula.
Insertion loss of a transcript: F010's block formula from the repo: max over unread runs [s..e] of (hi-lo)*2^-(s-1)*U(e-s+1,0)
(U via the repo's f010k_dc.D). Reconstruction loss: max over unread i of lam_i*(hi-lo)/2, lam_i = 2^-(i+1).
Game: open r, adversary v; reader picks second read j; adversary x. Loss is convex in x, so x = interval endpoints.
v on the grid 1/65520 (contains 1/5, 3/13, 1/63, 1/65). Controls: the same machinery gives task optima 3/104 and 1/40."""
import sys; sys.path.insert(0, '.')
from fractions import Fraction as Q
from experiments.f010k_dc import D
n = 4; lam = [None] + [Q(1, 2 ** (i + 1)) for i in range(1, n + 1)]
U0 = {m: D(m, 0)[0] for m in range(1, n + 1)}
def losses(reads):
    I = R = Q(0); i = 1
    while i <= n:
        if i in reads: i += 1; continue
        s = i
        while i <= n and i not in reads: i += 1
        e = i - 1; lo = reads.get(s - 1, Q(0)); hi = reads.get(e + 1, Q(1))
        I = max(I, (hi - lo) * Q(1, 2 ** (s - 1)) * U0[e - s + 1])
        for k in range(s, e + 1): R = max(R, lam[k] * (hi - lo) / 2)
    return I, R
def game(score, N=65520):
    best = None
    for r in range(1, n + 1):
        worst = Q(0)
        for a in range(N + 1):
            v = Q(a, N); vals = []
            for j in range(1, n + 1):
                if j == r: continue
                lo, hi = (Q(0), v) if j < r else (v, Q(1))
                vals.append(max(score(*losses({r: v, j: x})) for x in (lo, hi)))
            worst = max(worst, min(vals))
        best = worst if best is None or worst < best else best
        print('  opening', r, 'value', worst, flush=True)
    return best
print('task I (control, expect 3/104):'); AI = game(lambda I, R: I)
print('task R (control, expect 1/40):'); AR = game(lambda I, R: R)
print('joint Gamma (claim 65/63):'); G = game(lambda I, R: max(I / AI, R / AR))
print('RESULT', dict(A_I=str(AI), A_R=str(AR), Gamma=str(G), matches=(AI == Q(3, 104), AR == Q(1, 40), G == Q(65, 63))))
