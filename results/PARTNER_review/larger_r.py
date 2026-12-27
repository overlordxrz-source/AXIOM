"""Uses step 1 of the note (checked by hand): a side fixes nothing (<r readings), one combination (r, one missing) or two (r+1). All plans built from such sides, r = 2..7."""
import itertools as I, numpy as np
from minima import rank, P
# columns x1 x2 a1 a2 b1 b2 ; sharing = adding columns
def side(r, i, s):
    x, a, b = np.zeros((3, 6), dtype=np.int64); x[i] = 1; a[2+i] = 1; b[4+i] = 1; tot, own = (x+b, a) if s == 'y' else (x+a, b); o = np.zeros(6, dtype=np.int64)
    return [(0, o, o), (r, tot, o)] + [(r, own + k*tot, o) for k in range(1, r+1)] + [(r+1, tot, own)]
def merge(U, a, b):
    V = U.copy()
    if a: V[:, :, 2] += V[:, :, 3]; V[:, :, 3] = 0
    if b: V[:, :, 4] += V[:, :, 5]; V[:, :, 5] = 0
    return V
for r in range(2, 8):
    sides = [side(r, i, s) for i in (0, 1) for s in 'yz']; combos = list(I.product(*sides)); cost = np.array([sum(c[0] for c in k) for k in combos]); U = np.array([[v for c in k for v in c[1:]] for k in combos])
    tg = np.eye(6, dtype=np.int64)[:2]; add = lambda V, t: np.concatenate([V, np.broadcast_to(t, (len(V),)+t.shape)], 1); R = {}; F = {}
    for w, (a, b) in {'P': (1, 1), 'A': (1, 0), 'B': (0, 1), 'N': (0, 0)}.items(): V = merge(U, a, b) % P; R[w] = rank(V); F[w] = rank(add(V, tg)) == R[w]
    own = (rank(add(U % P, tg[:1])) == R['N']) | (rank(add(U % P, tg[1:])) == R['N'])
    out = []
    for al in ('', 'A', 'N', 'AN', 'AB', 'ABN'):
        v = F['P'].copy()
        for w in al: v &= F[w] | (R[w] > R['P'])
        m = cost[v].min(); c = v & (cost == m); out.append(f"P{al}: {m} ({c.sum()} plans, {(c & own).sum()} finish one; finish-one minimum {cost[v & own].min()})")
    print(f'r={r} [2r+2={2*r+2} 3r+1={3*r+1} 3r+2={3*r+2} 4r+1={4*r+1}; 8r={8*r} 4r^3={4*r**3}] ' + ' | '.join(out), flush=True)
