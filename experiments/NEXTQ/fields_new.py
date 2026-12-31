"""Ten new fields, written before any problem of them was drawn (research/preregistrations/NEXTQ.md), and the no-field control."""
import itertools
import numpy as np
from fields_practice import bits, lots


def signposts(r):
    """crossings with a sign left or right; does the way from the start end at home?"""
    n = r.integers(7, 10); G = []
    for i in range(n): G.append([int(r.integers(i + 1, min(i + 5, n) + 1)) if i < n - 1 else n for _ in range(2)])
    end = r.integers(0, 2, (n, 2)); F = []
    for x in bits(n):
        i = 0
        while True:
            j = G[i][x[i]]
            if j >= n: F.append(int(end[i][x[i]])); break
            i = j
    return lots(r, n), F
def diagnosis(r):
    """illnesses of different frequency, each with its list of signs: which illness is it?"""
    n = r.integers(7, 10); m = r.integers(8, 17); base = r.integers(0, 2, (3, n)); W = np.zeros(1 << n); F = np.zeros(1 << n, int); k = 0
    while k < m:
        x = base[r.integers(0, 3)] ^ (r.random(n) < .3); c = int(x @ (1 << np.arange(n)))
        if W[c] == 0: W[c] = r.uniform(.1, 1) ** 2; F[c] = k; k += 1
    return W, F
def board(r):
    """nine squares filled or not: is one of the lines full?"""
    L = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]; L = [L[i] for i in r.permutation(8)[:r.integers(3, 9)]]
    B = bits(9); return lots(r, 9), np.any([B[:, l].all(1) for l in L], 0)
def percolation(r):
    """open and blocked squares: does water run from the top row to the bottom row?"""
    h, w = [(3, 3), (4, 2), (2, 4), (3, 3)][r.integers(0, 4)]; n = h * w; F = []
    for x in bits(n):
        x = x.reshape(h, w); wet = np.zeros((h, w), int); wet[0] = x[0]
        for _ in range(n):
            p = np.pad(wet, 1); wet = x & (wet | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:])
        F.append(int(wet[-1].any()))
    return lots(r, n), F
def machine(r):
    """parts in groups, a group works if enough parts do, the machine if enough groups do"""
    n = r.integers(7, 10); g = r.integers(2, 5); cut = np.array_split(np.arange(n), g); B = bits(n)
    G = np.stack([B[:, c].sum(1) >= r.integers(1, len(c) + 1) for c in cut], 1); return lots(r, n), G.sum(1) >= r.integers(1, g + 1)
def game(r):
    """a game on numbered places, moves only downwards, some moves perhaps forbidden; who cannot move loses: does the first player win?"""
    k = r.integers(4, 6); M = [(a, b) for a in range(k) for b in range(a)]; n = min(len(M), int(r.integers(7, 10))) if k == 5 else 6
    M = sorted(M[i] for i in r.permutation(len(M))[:n]); F = []
    for x in bits(n):
        win = [0] * k
        for a in range(k): win[a] = int(any(y and p == a and not win[b] for (p, b), y in zip(M, x)))
        F.append(win[-1])
    return lots(r, n), F
def automaton(r):
    """a small machine reads a word letter by letter: does it stop in a good state?"""
    n = r.integers(7, 10); k = r.integers(3, 5); N = r.integers(0, k, (k, 2)); good = r.integers(0, 2, k); s = np.zeros(1 << n, int); B = bits(n)
    for i in range(n): s = N[s, B[:, i]]
    return lots(r, n), good[s]
def row(r):
    """an ordered row, places of different likelihood: where is the thing? ('is it further on than here?')"""
    n = r.integers(7, 10); W = np.zeros(1 << n); F = np.zeros(1 << n, int)
    for i in range(n + 1): x = (1 << i) - 1; W[x] = r.uniform(.1, 1) ** 2; F[x] = i
    return W, F
def puzzle(r):
    """statements known to be true about unknown facts: does a given claim hold?"""
    n = r.integers(7, 10); B = bits(n); ok = np.ones(1 << n, bool)
    for _ in range(r.integers(4, 9)):
        v = r.choice(n, 3, replace=False); s = r.integers(0, 2, 3); ok &= (B[:, v] == s).any(1)
    a, b, c = r.choice(n, 3, replace=False); s = r.integers(0, 2, 3); return lots(r, n) * ok, ((B[:, a] == s[0]) & (B[:, b] == s[1])) | (B[:, c] == s[2])
def jobs(r):
    """who can do which job: can three people be given three jobs?"""
    n = r.integers(7, 10); known = r.permutation(9)[n:]; val = r.integers(0, 2, 9 - n); free = [i for i in range(9) if i not in known]; B = np.zeros((1 << n, 9), int)
    B[:, free] = bits(n); B[:, known] = val; B = B.reshape(-1, 3, 3)
    return lots(r, n), np.any([B[:, 0, p[0]] & B[:, 1, p[1]] & B[:, 2, p[2]] for p in itertools.permutations(range(3))], 0)


NEW = dict(signposts=signposts, diagnosis=diagnosis, board=board, percolation=percolation, machine=machine, game=game, automaton=automaton, row=row, puzzle=puzzle, jobs=jobs)


def nofield(r):
    """NO FIELD: a rule given by lot. Results of all worlds thrown singly, or given out along random cuts so that small and large rules occur; sometimes only some worlds possible"""
    n = r.integers(7, 10); B = bits(n); L = int(r.choice([2, 2, 2, 3, 5]))
    if r.random() < .3: F = r.integers(0, L, 1 << n)
    else:
        F = np.zeros(1 << n, int)
        for _ in range(r.integers(3, 14)):
            v = r.choice(n, r.integers(1, 5), replace=False); F[(B[:, v] == r.integers(0, 2, len(v))).all(1)] = r.integers(0, L)
    W = lots(r, n)
    if r.random() < .3: W = W * (r.random(1 << n) < r.uniform(.05, .6))
    return W, F
