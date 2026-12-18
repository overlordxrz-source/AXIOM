"""X7 G1: forcing threshold of an exact group-completion deduction engine (practice seeds only).

Run: .venv/bin/python experiments/x7_g1_forcing.py OUT.jsonl [--smoke]

Engine ("told: this is a group"): starting from given Cayley-table entries, apply to a fixpoint
  identity   a*b=b or a*b=a reveals the identity e; then e*x = x*e = x
  inverse    a*b=e  =>  b*a=e
  assoc-fwd  a*b=d, b*c=f, d*c=g known  =>  a*f=g
  assoc-bwd  a*b=d, b*c=f, a*f=g known  =>  d*c=g
  latin      a cell with one candidate symbol; a symbol with one possible cell in a row or column
No search, no guessing. It REFUSES on any contradiction (two values for one cell, a repeated
symbol in a row or column, a cell or a row/column symbol with no place). Outcomes per instance:
complete (every cell filled), partial (fixpoint with empty cells), refused.
Soundness is checked against the true table on every filled cell.
"""
import json, sys
import numpy as np
from itertools import permutations, product


def cube_group():
    mats = []
    for perm in permutations(range(3)):
        for signs in product((1, -1), repeat=3):
            m = np.zeros((3, 3), dtype=int)
            for i, (j, s) in enumerate(zip(perm, signs)):
                m[i, j] = s
            if round(np.linalg.det(m)) == 1:
                mats.append(m)
    key = {m.tobytes(): i for i, m in enumerate(mats)}
    n = len(mats)
    T = np.array([[key[(mats[a] @ mats[b]).tobytes()] for b in range(n)] for a in range(n)])
    return T


def cyclic(n):
    return np.array([[(a + b) % n for b in range(n)] for a in range(n)])


def z2_z12():
    els = [(i, j) for i in range(2) for j in range(12)]
    key = {e: k for k, e in enumerate(els)}
    return np.array([[key[((a[0] + b[0]) % 2, (a[1] + b[1]) % 12)] for b in els] for a in els])


def relabel(T, rng):
    n = len(T)
    p = rng.permutation(n)            # new label of old element
    inv = np.argsort(p)
    return p[T[np.ix_(inv, inv)]]


def isotope(T, rng):
    """x o y = g(T[a(x), b(y)]) with random permutations: a Latin square, generally not associative."""
    n = len(T)
    a, b, g = rng.permutation(n), rng.permutation(n), rng.permutation(n)
    return g[T[np.ix_(a, b)]]


def is_associative(T):
    n = len(T)
    A = T[T, :]                  # A[a,b,c] = (a*b)*c  via T[T[a,b], c]
    B = T[:, T]                  # B[a,b,c] = a*(b*c)  via T[a, T[b,c]]
    return bool((A == B).all())


class Contradiction(Exception):
    pass


def deduce(G, n, max_pass=200):
    """G: n x n int array, -1 = unknown. Returns (G, status)."""
    G = G.copy()
    e = None

    def put(updates):
        changed = False
        for (a, b), v in updates.items():
            if G[a, b] == -1:
                G[a, b] = v; changed = True
            elif G[a, b] != v:
                raise Contradiction
        return changed

    def add(upd, a, b, v):
        if (a, b) in upd and upd[(a, b)] != v:
            raise Contradiction
        upd[(a, b)] = v

    try:
        for _ in range(max_pass):
            upd = {}
            # latin consistency
            for M in (G, G.T):
                for r in range(n):
                    row = M[r][M[r] >= 0]
                    if len(row) != len(set(row.tolist())):
                        raise Contradiction
            # identity
            if e is None:
                aa, bb = np.nonzero(G >= 0)
                for a, b in zip(aa, bb):
                    if G[a, b] == b:
                        e = int(a); break
                    if G[a, b] == a:
                        e = int(b); break
            if e is not None:
                for x in range(n):
                    add(upd, e, x, x); add(upd, x, e, x)
                aa, bb = np.nonzero(G == e)
                for a, b in zip(aa, bb):
                    add(upd, int(b), int(a), e)
            # associativity, vectorised over all (a,b,c)
            K = G >= 0
            a_idx, b_idx = np.nonzero(K)                     # a*b = d known
            if len(a_idx):
                d = G[a_idx, b_idx]
                Fb = G[b_idx, :]                             # b*c = f for all c
                Gd = G[d, :]                                 # d*c = g for all c
                kf = Fb >= 0
                # forward: f, g known -> a*f = g
                m = kf & (Gd >= 0)
                rows, cs = np.nonzero(m)
                for r, c in zip(rows, cs):
                    add(upd, int(a_idx[r]), int(Fb[r, c]), int(Gd[r, c]))
                # backward: f known, a*f known -> d*c = a*f
                af = np.where(kf, G[a_idx[:, None], np.where(kf, Fb, 0)], -1)
                m2 = kf & (af >= 0)
                rows, cs = np.nonzero(m2)
                for r, c in zip(rows, cs):
                    add(upd, int(d[r]), int(c), int(af[r, c]))
            # latin single candidate / single place
            for a in range(n):
                for b in range(n):
                    if G[a, b] == -1:
                        used = set(G[a][G[a] >= 0].tolist()) | set(G[:, b][G[:, b] >= 0].tolist())
                        cand = [s for s in range(n) if s not in used]
                        if not cand:
                            raise Contradiction
                        if len(cand) == 1:
                            add(upd, a, b, cand[0])
            for a in range(n):
                missing = set(range(n)) - set(G[a][G[a] >= 0].tolist())
                for s in missing:
                    places = [b for b in range(n) if G[a, b] == -1 and s not in set(G[:, b].tolist())]
                    if not places:
                        raise Contradiction
                    if len(places) == 1:
                        add(upd, a, places[0], s)
                missing = set(range(n)) - set(G[:, a][G[:, a] >= 0].tolist())
                for s in missing:
                    places = [r for r in range(n) if G[r, a] == -1 and s not in set(G[r].tolist())]
                    if not places:
                        raise Contradiction
                    if len(places) == 1:
                        add(upd, places[0], a, s)
            if not put(upd):
                break
    except Contradiction:
        return G, 'refused'
    return G, ('complete' if (G >= 0).all() else 'partial')


def givens(T, frac, rng, wrong=0.0):
    n = len(T)
    cells = rng.permutation(n * n)[:round(frac * n * n)]
    G = -np.ones((n, n), dtype=int)
    for c in cells:
        G[c // n, c % n] = T[c // n, c % n]
    if wrong:
        bad = rng.permutation(cells)[:round(wrong * len(cells))]
        for c in bad:
            a, b = c // n, c % n
            G[a, b] = (T[a, b] + rng.integers(1, n)) % n
    return G


def main():
    smoke = '--smoke' in sys.argv
    out = open(sys.argv[1], 'x')
    seed = 7711 if smoke else 7710             # practice seeds; 7700 was X7 G0's
    rng = np.random.default_rng(seed)
    O = cube_group()
    assert len(O) == 24 and is_associative(O)
    tables = {'O': O, 'Z24': cyclic(24), 'Z2xZ12': z2_z12()}
    fracs = [.01, .02, .03, .04, .05, .075, .10, .15, .20] if not smoke else [.10, .30]
    draws = 3 if smoke else 20
    for name, T0 in tables.items():
        for f in fracs:
            for k in range(draws):
                T = relabel(T0, rng)
                G, st = deduce(givens(T, f, rng), 24)
                filled = G >= 0
                wrong_cells = int(((G != T) & filled).sum())
                rec = dict(table=name, frac=f, draw=k, status=st, filled=int(filled.sum()), wrong_filled=wrong_cells)
                out.write(json.dumps(rec) + '\n'); out.flush()
    # targets the engine should refuse
    for f in ([.40] if not smoke else [.40]):
        for k in range(draws):
            T = relabel(O, rng)
            G, st = deduce(givens(T, f, rng, wrong=.10), 24)
            out.write(json.dumps(dict(table='O_10pct_wrong', frac=f, draw=k, status=st, filled=int((G >= 0).sum()))) + '\n')
            I = isotope(O, rng)
            assoc = is_associative(I)
            G, st = deduce(givens(I, f, rng), 24)
            out.write(json.dumps(dict(table='O_isotope', frac=f, draw=k, status=st, associative=assoc, filled=int((G >= 0).sum()))) + '\n')
    out.close()


if __name__ == '__main__':
    main()
