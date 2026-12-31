"""Twelve new fields for OWNPROP2, four of each sort; written before any learner saw them. Same frame as OWNPROP/fields.py: 20 yes/no things of a hidden arrangement, places by lot."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "OWNPROP"))
import numpy as np
from fields import some, N


# ---- implies
def rights(r, k):  # rank and seniority: a right needs at least so much of both
    a, b = r.integers(0, 5, (2, 24)); u, v = r.integers(0, 5, (k, 1)), r.integers(0, 5, (k, 1)); return some((u >= a) & (v >= b), r)


def rings(r, k):  # a signal from one of three towers reaches every place within its strength
    d = r.random((3, 24)); w = r.integers(0, 3); s = r.random((k, 3)) * [1 if i == w else .5 for i in range(3)]; t = r.integers(0, 3, 24); return some(s[:, t] > d[t, np.arange(24)] * np.where(t == w, 1, .5), r)


def spread(r, k):  # an illness passes along one-way contacts, starts at one or two people
    E = r.random((N, N)) < .07; R = E | np.eye(N, dtype=bool)
    for _ in range(5): R = (R.astype(int) @ R.astype(int)) > 0
    return some(R[r.integers(0, N, k)] | R[r.integers(0, N, k)], r)


def stages(r, k):  # three works, each with ordered stages done, of unlike speed
    c = [9, 6, 5]; g = r.random((k, 1)); return some(np.concatenate([((.5 * g + .5 * r.random((k, 1))) * (n + 1)) > np.arange(1, n + 1) for n in c], 1), r)


# ---- exactly one of
def seats(r, k):  # who sits on which of 5 seats; two people never side by side
    out = []
    while len(out) < k:
        q = r.permutation(5)[:4]
        if abs(q[0] - q[1]) > 1: out.append(np.eye(5, dtype=bool)[q].ravel())
    return some(np.stack(out), r)


def dials(r, k):  # two dials of 10 marks, turned by lot with a favourite region
    c = r.integers(0, 10, 2); return some(np.concatenate([np.eye(10, dtype=bool)[(c[i] + r.binomial(9, .5, k) + r.integers(0, 3, k)) % 10] for i in (0, 1)], 1), r)


def routes(r, k):  # a parcel is in one place in each of 4 hours, moves along few roads
    A = r.dirichlet(np.ones(5) * .5, 5); p = r.integers(0, 5, k); L = [p]
    for _ in range(3): p = (r.random((k, 1)) > A[p].cumsum(1)).sum(1).clip(0, 4); L.append(p)
    return some(np.concatenate([np.eye(5, dtype=bool)[q] for q in L], 1), r)


def shifts(r, k):  # 5 days, one of 4 workers a day, never the same two days running
    p = r.integers(0, 4, k); L = [p]
    for _ in range(4): p = (p + r.integers(1, 4, k)) % 4; L.append(p)
    return some(np.concatenate([np.eye(4, dtype=bool)[q] for q in L], 1), r)


# ---- even sums
def checks(r, k):  # pairs of bits each with a check digit, some bits used in several
    X = r.random((k, 8)) < .5; P = np.array([(a, b) for a in range(8) for b in range(a)])[r.permutation(28)[:12]]; return some(np.concatenate([X, X[:, P[:, 0]] ^ X[:, P[:, 1]]], 1), r)


def paths(r, k):  # same or other colour along a line of 10 beads: neighbours, and beads two and three apart
    b = r.integers(0, 2, (k, 10)); return some(np.concatenate([b[:, d:] ^ b[:, :-d] for d in (1, 2, 3)], 1).astype(bool), r)


def mirrors(r, k):  # 6 mirrors in or out; each of 20 beams passes some of them and ends left or right
    B = np.array([[(m >> i) & 1 for i in range(6)] for m in r.permutation(np.arange(1, 64))[:N]]); return some((r.integers(0, 2, (k, 6)) @ B.T) % 2, r)


def loops(r, k):  # closed walks on six towns: at each town an even number of the 15 roads used; also whether just one of two roads was used, for ten pairs
    E = [(a, b) for a in range(6) for b in range(a)]; C = np.zeros((k, 15), int)
    T = [(a, b, c) for a in range(6) for b in range(a) for c in range(b)]; X = r.integers(0, 2, (k, len(T)))
    for t, (a, b, c) in enumerate(T):
        for e in ((a, b), (a, c), (b, c)): C[:, E.index(e)] ^= X[:, t]
    W = C[:, r.permutation(15)[:10]] ^ C[:, r.permutation(15)[:10]]
    return some(np.concatenate([C, W], 1), r)


NEW = {"implies": [rights, rings, spread, stages], "one of": [seats, dials, routes, shifts], "even sums": [checks, paths, mirrors, loops]}
