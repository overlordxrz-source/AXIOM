"""F018 step 0: count non-trivial problem pairs per map class at small n. Counts only; no optimal values computed.

Problem P: worlds 0..n-1 (uniform prior), truth f non-constant, a family of tests (non-trivial bipartitions,
taken up to complement), prices in {1,2,3}. P is *solvable* if its tests separate every pair of worlds with
different f (then some tree determines f).

Map classes counted (pairs P -> Q):
  quotient: a partition pi of the worlds into f-constant classes, at least one class of size >= 2; Q keeps only
            tests that are unions of classes (weights = class sizes). Non-trivial iff Q is solvable, Q has a promise
            where f is non-constant (always, since f non-constant), and P has at least one test Q lacks.
  extension: Q = P minus one test, Q still solvable.
  module:   a subset M (|M| >= 2, f non-constant on M) such that the restriction of P to M is solvable.
Prices do not affect existence, so pairs are counted per test family and multiplied by 3^(#tests).
"""
import itertools, json, sys


def tests_of(n):
    full = (1 << n) - 1
    return [m for m in range(1, full) if m < (full ^ m)]


def solvable(n, f, fam, worlds=None):
    ws = range(n) if worlds is None else worlds
    for a, b in itertools.combinations(ws, 2):
        if f[a] != f[b] and not any(((t >> a) & 1) != ((t >> b) & 1) for t in fam):
            return False
    return True


def partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def count(n, max_fam):
    T = tests_of(n)
    fs = [f for f in itertools.product((0, 1), repeat=n) if 0 < sum(f) < n and f[0] == 0]  # f up to complement
    out = dict(n=n, tests=len(T), f_classes=len(fs), max_family=max_fam, problems=0,
               quotient_pairs=0, extension_pairs=0, module_pairs=0)
    for f in fs:
        parts = [p for p in partitions(list(range(n)))
                 if any(len(c) > 1 for c in p) and all(len({f[w] for w in c}) == 1 for c in p)]
        cls = [[sum(1 << w for w in c) for c in p] for p in parts]
        mods = [M for r in range(2, n) for M in itertools.combinations(range(n), r) if len({f[w] for w in M}) == 2]
        for k in range(1, max_fam + 1):
            for fam in itertools.combinations(T, k):
                if not solvable(n, f, fam):
                    continue
                w = 3 ** k
                out['problems'] += w
                for cmasks in cls:
                    keep = [t for t in fam if all((t & c) in (0, c) for c in cmasks)]
                    if len(keep) < k and solvable(n, f, keep):
                        out['quotient_pairs'] += w
                out['extension_pairs'] += w * sum(solvable(n, f, fam[:i] + fam[i + 1:]) for i in range(k))
                out['module_pairs'] += w * sum(solvable(n, f, fam, M) for M in mods)
    return out


if __name__ == '__main__':
    # control: number of non-trivial bipartitions up to complement is 2^(n-1) - 1
    for n in (3, 4, 5):
        assert len(tests_of(n)) == 2 ** (n - 1) - 1
    # control: Bell numbers
    assert [sum(1 for _ in partitions(list(range(k)))) for k in range(1, 6)] == [1, 2, 5, 15, 52]
    res = [count(4, 7), count(5, 5)]
    for r in res:
        print(json.dumps(r))
    json.dump(res, open(sys.argv[1], 'x'), indent=1)
