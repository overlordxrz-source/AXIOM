"""Independent checks of Astra note page 4 (and the page-5 boundary example).
(1) Discretised n=4, K=2, original weights, full t grid; generic minimax (F024). Integer units 1/(2^(n+1)*2g) for BOTH
    task I (threshold insertion) and task R (loss max_i lam_i |a_hat_i - a_i|; leaf = max_i lam_i*range_i/2, coordinates
    decouple). Reports A_I, A_R, forced openings, and the joint factor Gamma_g = min_pi max_w max_h leaf_h / A_h(g).
(2) The one-observation conflict at a_2 = 11/50 via the REPO's insertion recursion D (F010k) and direct R algebra.
(3) Boundary example (page 5) by brute force on a grid."""
import sys, json, numpy as np
from fractions import Fraction as Q
sys.path.insert(0, 'experiments'); sys.path.insert(0, '.')
from f024_saddle import generic
from f025_fakes import build_full
from experiments.f010k_dc import D
n, K = 4, 2
for g in (10, 20, 30):
    X, C = build_full(n, g); X = np.array(X, dtype=np.int64)
    w = np.array([2 ** (n - i) for i in range(1, n + 1)], dtype=np.int64)
    leafI = lambda m: int(C[m].max(axis=0).min(axis=1).max()) if m.any() else 0
    leafR = lambda m: int((w * (X[m].max(axis=0) - X[m].min(axis=0))).max()) if m.any() else 0   # 2^(n-i)*range = lam_i*range/2 in units
    AI = generic(n, X, leafI, K)[0]; AR = generic(n, X, leafR, K)[0]
    unit = Q(1, 2 ** (n + 1) * 2 * g)
    def forced(leaf):
        out = []
        for p in range(n):
            worst = 0
            for v in range(g + 1):
                sel = X[:, p] == v
                if sel.any():
                    Xs = X[sel]; idx = np.flatnonzero(sel)
                    worst = max(worst, generic(n, Xs, lambda m, idx=idx: leaf(np.isin(np.arange(len(X)), idx[m])), K - 1)[0])
            out.append(int(worst))
        return out
    fI, fR = forced(leafI), forced(leafR)
    leafJ = lambda m: max(leafI(m) * AR, leafR(m) * AI)
    AJ = generic(n, X, leafJ, K)[0]
    print(json.dumps(dict(g=g, A_I=str(AI * unit), A_R=str(AR * unit), forced_I=fI, forced_R=fR, open_I=[p + 1 for p in range(n) if fI[p] == AI], open_R=[p + 1 for p in range(n) if fR[p] == AR],
                          Gamma_g=str(Q(int(AJ), int(AI) * int(AR))), continuum_claims=dict(A_I='3/104', A_R='1/40', Gamma='65/63'))), flush=True)
# (2) conflict after one observation, a_2 = v = 11/50
v = Q(11, 50)
read1 = (1 - v) * Q(1, 4) * D(2, 0)[0]                 # insertion: read a_1, tail {3,4} unread
readtail = max(v * D(1, 0)[0], (1 - v) * Q(1, 4) * D(2, 1)[0])
lam = [Q(1, 4), Q(1, 8), Q(1, 16), Q(1, 32)]
R_read1 = lam[2] * (1 - v) / 2                          # R: tail block {3,4} spans [v,1]; max lam there is lam_3
R_read3 = max(lam[0] * v / 2, lam[3] * (1 - v) / 2)     # adversary sets a_3 = v
R_read4 = max(lam[0] * v / 2, lam[2] * (1 - v) / 2)     # adversary sets a_4 = 1
print(json.dumps(dict(v=str(v), insertion=dict(read1=str(read1), read_tail=str(readtail), opt='3/104', read1_exceeds_opt=read1 > Q(3, 104), tail_within=readtail <= Q(3, 104)),
                      reconstruction=dict(read1=str(R_read1), read3=str(R_read3), read4=str(R_read4), opt='1/40', skip1_exceeds=min(R_read3, R_read4) > Q(1, 40), read1_within=R_read1 <= Q(1, 40)))))
# R with opening 2, continuum, by hand: min(read1, read3) maximised over v
best = max((min(lam[2] * (1 - x) / 2, max(lam[0] * x / 2, lam[3] * (1 - x) / 2)), x) for x in [Q(i, 1000) for i in range(1001)])
print('R opening-2 continuum value (grid 1/1000 on a_2):', best[0], 'at a_2 =', best[1])
# (3) boundary example: items a<=b, c free; lam = 1, 1, 1/2. One read, two unread. Grid g=12.
g = 12; lamB = [1, 1, Q(1, 2)]
worlds = [(a, b, c) for a in range(g + 1) for b in range(a, g + 1) for c in range(g + 1)]
def ins_loss(cands, t2):   # t2 = 2t on grid 0..2g; decoder chooses, per item, side ('above' / 'below'), must respect a<=b
    best = None
    for sa in (0, 1):
        for sb in (0, 1):
            if sa > sb: continue        # a above t but b below t is impossible for a <= b: not a consistent decoding
            for sc in (0, 1):
                s = (sa, sb, sc)
                worst = max(sum(lamB[i] * (Q(max(t2 - 2 * x[i], 0), 2 * g) if s[i] else Q(max(2 * x[i] - t2, 0), 2 * g)) for i in range(3)) for x in cands)
                best = worst if best is None else min(best, worst)
    return best
def sum_loss(cands):
    vals = [sum(lamB[i] * Q(x[i], g) for i in range(3)) for x in cands]; return (max(vals) - min(vals)) / 2
for r, name in ((0, 'a'), (1, 'b'), (2, 'c')):
    ins = max(max(ins_loss([x for x in worlds if x[r] == val], t2) for t2 in range(2 * g + 1)) for val in range(g + 1))
    sm = max(sum_loss([x for x in worlds if x[r] == val]) for val in range(g + 1))
    print(json.dumps(dict(boundary_read=name, insertion=str(ins), sum_estimation=str(sm))))
print('claims: insertion read c 2/3 vs a,b 3/4; sum read a,b 3/4 vs c 1')
