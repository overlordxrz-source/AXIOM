"""Fields for the check for room. A field draws a hidden arrangement ('instance'); the instance draws states of 20 yes/no things.
Three sorts of regularity, never told to a learner unless the arm says so: implies | exactly one of | even sums."""
import numpy as np
N = 20


def some(X, r):
    """keep 20 things by lot, in an order by lot, the same for every state"""
    return X[:, r.permutation(X.shape[1])[:N]].astype(np.int8)


# ---- implies
def scales(r, k):
    c = [7, 7, 6]; return some(np.concatenate([(r.integers(0, n + 1, (k, 1)) > np.arange(n)) for n in c], 1), r)


def skills(r, k):  # a skill is known only if its earlier skills are
    P = [r.choice(i, min(i, r.integers(1, 3)), replace=False) if i > 2 else [] for i in range(N)]; X = np.zeros((k, N), bool)
    for i in range(N): X[:, i] = (r.random(k) < .75) & (X[:, P[i]].all(1) if len(P[i]) else True)
    return some(X, r)


def river(r, k):  # dye put in at some places flows down a tree
    p = [-1] + [r.integers(max(0, i - 4), i) for i in range(1, N)]; X = r.random((k, N)) < .08
    for i in range(N - 1, 0, -1): X[:, p[i]] |= X[:, i]
    return some(X, r)


def kinds(r, k):  # an animal and all the kinds above it
    p = [-1, -1] + [r.integers(0, i) for i in range(2, N)]; U = np.zeros((N, N), bool)
    for i in range(N):
        U[i, i] = 1
        if p[i] >= 0: U[i] |= U[p[i]]
    return some(U[r.integers(0, N, k)] | U[r.integers(0, N, k)], r)


# ---- exactly one of
def jobs(r, k): return some(np.stack([np.eye(5, dtype=bool)[r.permutation(5)][:4].ravel() for _ in range(k)]), r)


def slots(r, k):
    w = r.dirichlet(np.ones(4) * 3, 5); return some(np.stack([np.eye(4, dtype=bool)[[r.choice(4, p=w[i]) for i in range(5)]].ravel() for _ in range(k)]), r)


def colours(r, k):  # neighbours on a ring of 5 differ, 4 colours
    E = [(i, (i + 1) % 5) for i in range(5)]; Z = r.integers(0, 4, (k * 12 + 300, 5)); Z = Z[np.all([Z[:, a] != Z[:, b] for a, b in E], 0)][:k]; return some(np.eye(4, dtype=bool)[Z].reshape(k, -1), r)


def boxes(r, k):  # each thing of a kind lies in one of a few boxes of different number
    c = [7, 5, 4, 4]; return some(np.concatenate([np.eye(n, dtype=bool)[r.integers(0, n, k)] for n in c], 1), r)


# ---- even sums
def lamps(r, k):  # 7 switches, 13 lamps, each lamp hangs on 2 or 3 switches
    S = r.random((k, 7)) < .5; return some(np.concatenate([S] + [S[:, r.choice(7, r.integers(2, 4), replace=False)].sum(1, keepdims=True) % 2 for _ in range(13)], 1), r)


def code(r, k):
    G = r.random((7, N)) < .35; return some((r.integers(0, 2, (k, 7)) @ G) % 2, r)


def borders(r, k):  # which roads cross a border: 8 towns on two sides
    E = np.array([(a, b) for a in range(8) for b in range(a)])[r.permutation(28)[:N]]; Z = r.integers(0, 2, (k, 8)); return some(Z[:, E[:, 0]] != Z[:, E[:, 1]], r)


def turns(r, k):  # yes/no difference between neighbours in a 4 by 5 grid of row and column flips
    a, b = r.integers(0, 2, (k, 4, 1)), r.integers(0, 2, (k, 1, 5)); return some(((a + b) % 2).reshape(k, -1) ^ (r.random((1, N)) < .5), r)


SORTS = {"implies": [scales, skills, river, kinds], "one of": [jobs, slots, colours, boxes], "even sums": [lamps, code, borders, turns]}
