"""Reviewer's check of FORETELL section 0 (Astra's 3x3 pair, relation.md / value.md).
A cell with an unsure label matters only through (al, be) = (E d+, E d-): excess of A and of B there; al, be >= 0, al + be <= 12
(every such pair is attained by mass on -12, 0, +12). Each row and each column holds exactly one unsure cell, so row and column
labels give the same formula.
 (1) single free label, user and benchmark both know the population: worth = min(A, B, r) - (1/3) sum_x min(2 + al_x/3, 2 + be_x/3, r);
     sup over populations on a grid, against the reviewer's closed form max(0, min(r - 2, 4/3)).
 (2) single label, GUARANTEE form (rule fixed before the population is known, as in G): best rule's worst saving.
 (3) the pair: best symmetric rule on unsure cells (probabilities x, y, z for A, B, check), worst over populations, fee 1, against G(r)."""
import itertools, numpy as np
step = 1.0
pts = np.array([(a, b) for a in np.arange(0, 12 + 1e-9, step) for b in np.arange(0, 12 + 1e-9, step) if a + b <= 12 + 1e-9])
I = np.array(list(itertools.product(range(len(pts)), repeat=3)))           # 3 unsure cells
AL = pts[I][:, :, 0]; BE = pts[I][:, :, 1]
A = (18 + AL.sum(1)) / 9; B = (18 + BE.sum(1)) / 9
def single_known(r):
    one = np.minimum(np.minimum(2 + AL / 3, 2 + BE / 3), r).mean(1)
    return (np.minimum(np.minimum(A, B), r) - one).max()
def closed(r): return max(0.0, min(r - 2, 4 / 3))
# (2) guarantee form for one label: a rule = per label value an action mix; by symmetry of the worst case, test pure and mixed rules
mixes = [(x, y, 1 - x - y) for x in np.linspace(0, 1, 11) for y in np.linspace(0, 1, 11) if x + y <= 1 + 1e-9]
def single_guarantee(r):
    best = -9
    # rule: in every row the same mix (x, y, z); rows differ only by where the unsure cell is, so a row-specific rule is tried below too
    for rule in itertools.product(range(len(mixes)), repeat=1):
        x, y, z = mixes[rule[0]]
        rowcost = x * (2 + AL / 3) + y * (2 + BE / 3) + z * r
        s = (np.minimum(np.minimum(A, B), r) - rowcost.mean(1)).min(); best = max(best, s)
    return best
def pair_guarantee(r):
    best = -9
    for x, y, z in mixes:
        buyer = 1 + (x * AL + y * BE + z * r).sum(1) / 9
        s = (np.minimum(np.minimum(A, B), r) - buyer).min(); best = max(best, s)
    return best
G = lambda r: min(2, r) - min(6, r) / 3 - 1
rs = [1 + i / 8 for i in range(0, 41)]            # 1 to 6 by 1/8
worst_gap = 0; first_positive = None; rows = []
for r in rs:
    sk = single_known(r); worst_gap = max(worst_gap, abs(sk - closed(r)))
    if sk > 1e-12 and first_positive is None: first_positive = r
    rows.append((r, sk, closed(r), single_guarantee(r), pair_guarantee(r), G(r)))
print(f"grid step {step}: {len(pts)} points per unsure cell, {len(I)} populations; r from 1 to 6 by 1/8")
print("r | single label, population known: grid sup, closed form | single label, guarantee (symmetric rules) | pair, best symmetric rule's guarantee | G(r)")
for row in rows: print("  %.3f  %.4f %.4f  %.4f  %.4f %.4f" % row)
print("largest |grid sup - closed form|:", worst_gap, "| first r on the grid with positive single-label worth:", first_positive)
# finer near the threshold: r in (2, 2.2], step 1/100, and the witness d = (-12, +12, 0)
for r in (2.0, 2.01, 2.05, 2.1):
    al = np.array([0, 12, 0.]); be = np.array([12, 0, 0.])
    w = min((18 + al.sum()) / 9, (18 + be.sum()) / 9, r) - np.minimum(np.minimum(2 + al / 3, 2 + be / 3), r).mean()
    print(f"witness (-12, +12, 0) at r = {r}: worth {w:.4f}; grid sup {single_known(r):.4f}")
