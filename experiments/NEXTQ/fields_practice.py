"""Seven practice fields. Each gives problems (W, F) with 7 to 9 questions (or worlds told apart by so many)."""
import itertools
import numpy as np


def bits(n): return ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1).astype(int)
def lots(r, n):
    """each answer has its own chance, answers independent"""
    p = r.uniform(.2, .8, n); B = bits(n); return np.prod(np.where(B == 1, p, 1 - p), 1)


def network(r):
    """roads open or closed: can one get from the first to the last town?"""
    n = r.integers(7, 10); k = r.integers(5, 7); E = list(itertools.combinations(range(k), 2)); E = [E[i] for i in r.permutation(len(E))[:n]]; F = []
    for x in bits(n):
        c = list(range(k))
        for (a, b), y in zip(E, x):
            if y: c = [c[a] if z == c[b] else z for z in c]
        F.append(int(c[0] == c[-1]))
    return lots(r, n), F
def vote(r):
    """votes of different weight: is the motion carried?"""
    n = r.integers(7, 10); w = r.integers(1, 10, n); s = bits(n) @ w; return lots(r, n), s >= r.integers(w.sum() // 3, 2 * w.sum() // 3 + 1)
def pattern(r):
    """a word of zeros and ones: does a given piece occur in it?"""
    n = r.integers(7, 10); k = r.integers(2, 5); w = r.integers(0, 2, k); B = bits(n)
    return lots(r, n), np.any([np.all(B[:, i:i + k] == w, 1) for i in range(n - k + 1)], 0)
def rules(r):
    """facts and if-then rules: does the goal follow?"""
    n = r.integers(7, 10); h = r.integers(2, 5); R = []
    for g in range(h):
        for _ in range(r.integers(2, 4)): R.append((r.choice(n + g, r.integers(1, 4), replace=False), n + g))
    B = np.c_[bits(n), np.zeros((1 << n, h), int)]
    for body, g in R: B[:, g] |= B[:, body].all(1)      # rules of lower goals come first
    return lots(r, n), B[:, -1]
def arithmetic(r):
    """two numbers digit by digit: does their weighted sum leave a given rest, or exceed a bound?"""
    n = r.integers(7, 10); a = n // 2; B = bits(n); x = B[:, :a] @ (1 << np.arange(a)); y = B[:, a:] @ (1 << np.arange(n - a))
    if r.random() < .5: return lots(r, n), x > y
    k = r.integers(3, 6); return lots(r, n), (x + r.integers(1, k) * y) % k == 0
def cells(r):
    """a row of cells changing by a neighbour rule: what is the middle cell after some steps?"""
    s = r.integers(3, 5); n = 2 * s + 1; rule = r.integers(1, 255); B = bits(n)
    for _ in range(s): B = (rule >> (4 * B[:, :-2] + 2 * B[:, 1:-1] + B[:, 2:])) & 1
    return lots(r, n), B[:, 0]
def order(r):
    """four things, compared in pairs, some orders likelier: which comes at a given place, or what is the whole order?"""
    P = list(itertools.combinations(range(4), 2)); W = np.zeros(64); F = np.zeros(64, int); s = r.uniform(.3, 3, 4); goal = r.integers(0, 5)
    for i, p in enumerate(itertools.permutations(range(4))):
        x = sum(int(p.index(a) < p.index(b)) << j for j, (a, b) in enumerate(P)); w = 1.0; left = list(range(4))
        for z in p: w *= s[z] / s[left].sum(); left.remove(z)
        W[x] = w; F[x] = i if goal == 4 else p[goal]
    return W, F


PRACTICE = dict(network=network, vote=vote, pattern=pattern, rules=rules, arithmetic=arithmetic, cells=cells, order=order)


def draw(f, r):
    while True:
        W, F = f(r); W = np.asarray(W); F = np.asarray(F).astype(int); u = F[W > 0]
        if min(np.mean(u == u[0]), 1) < .97: return W, F
