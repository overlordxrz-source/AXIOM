"""F018 post hoc correction (after independent review): the stamped nsplit accepted any test whose induced partition is
in A*(S), even a dearer one. Here a test counts only if it is itself cost-minimising at S. Class 4 only; stamped code
unchanged and imported. python -m experiments.f018_nsplit_fix OUT"""
import json, sys
from functools import lru_cache
from experiments.f018 import solver, problems, partitions, quotient, N, FULL


def nsplit_fixed(f, fam, price, V, classes):
    W = lambda S: bin(S).count('1')
    const = lambda S: len({f[i] for i in range(N) if S >> i & 1}) <= 1

    @lru_cache(None)
    def go(S):
        if const(S): return 0
        best = None
        for t in fam:
            a, b = S & t, S & ~t
            if not (a and b): continue
            if price[t] + (W(a) * V(a) + W(b) * V(b)) / W(S) != V(S): continue  # the test itself must be optimal
            v = int(any((t & c) not in (0, c) for c in classes)) + go(a) + go(b)
            best = v if best is None or v < best else best
        return best
    return go(FULL)


def main(out):
    hist = {}; c = dict(quot_pairs=0, quot_lift=0, quot_fail=0)
    for f, fam, price in problems(False):
        V, _, _, _ = solver(f, fam, price, (1,) * N)
        for part in partitions(list(range(N))):
            if not any(len(x) > 1 for x in part) or any(len({f[w] for w in x}) > 1 for x in part): continue
            qf, qfam, qprice, qw = quotient(f, fam, price, part)
            if len(qfam) == len(set(fam)) and all(qprice.get(m) for m in qfam) and len(qfam) == len(fam): continue
            Vq, _, _, _ = solver(qf, qfam, qprice, qw); vq = Vq((1 << len(part)) - 1)
            if vq is None: continue
            c['quot_pairs'] += 1
            if vq == V(FULL): c['quot_lift'] += 1; continue
            c['quot_fail'] += 1; k = nsplit_fixed(f, fam, price, V, tuple(sum(1 << w for w in x) for x in part))
            hist[k] = hist.get(k, 0) + 1
    c['fail_nsplit_hist'] = {str(k): v for k, v in sorted(hist.items())}
    print(json.dumps(c), file=out, flush=True)


if __name__ == '__main__':
    from fractions import Fraction as Q
    f = (0, 0, 0, 1); fam = (1, 6, 7); price = {1: Q(2), 6: Q(1), 7: Q(3)}
    V, _, _, _ = solver(f, fam, price, (1,) * N)
    assert nsplit_fixed(f, fam, price, V, (3, 4, 8)) == 2  # reviewer's minimal case: the stamped code gives 1
    main(open(sys.argv[1], 'x'))
