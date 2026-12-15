"""Regroup maximal like-connective blocks in F002, preserving each leaf label."""
from functools import cache
from experiments.f002 import formula, optimum, trees
import json
import resource


def flatten(t, op):
    if isinstance(t, int) or t[0] != op:
        return [t]
    return flatten(t[1], op) + flatten(t[2], op)


def regroup(t):
    if isinstance(t, int):
        return t, 2, 1, 2
    op = t[0]
    kids = list(map(regroup, flatten(t, op)))

    @cache
    def solve(subset):
        if len(subset) == 1:
            return kids[subset[0]]
        options = []
        for i in subset:
            a, m, u, c = kids[i]
            b, n, v, d = solve(tuple(j for j in subset if j != i))
            yes = u*v if op == '&' else m*n-(m-u)*(n-v)
            cost = c*n + (u if op == '&' else m-u)*d
            options.append(((op, a, b), m*n, yes, cost))
        return min(options, key=lambda entry: entry[-1])
    answer = solve(tuple(range(len(kids))))
    solve.cache_clear()
    return answer


def audit(n):
    masks = [sum(1 << w for w in range(2**n) if w >> i & 1) for i in range(n)]
    total = gaps = repaired = 0
    for t in trees(n):
        total += 1
        target, m, yes, old, _ = formula(t,masks)
        new, den, count, cost = regroup(t)
        best, _ = optimum(target,masks,(1 << m)-1)
        if formula(new,masks)[:4] != (target,m,yes,cost) or (den,count) != (m,yes):
            raise ValueError('reconstruction')
        if not best <= cost <= old:
            raise ValueError('out of bounds')
        if best < old:
            gaps += 1
            repaired += cost == best
    return dict(n=n, total=total, gaps=gaps, repaired=repaired)


if __name__ == '__main__':
    w = ('|', ('&',0,1), ('|',2,('&',3,('&',4,5))))
    m = [sum(1 << x for x in range(64) if x >> i & 1) for i in range(6)]
    if formula(w,m)[3] != 162 or regroup(w)[3] != 154 or formula(w,m)[0] == formula(('&',*w[1:]),m)[0]:
        raise ValueError('controls')
    for n in range(1,7):
        print(json.dumps(audit(n)), flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512*1024**2:
            raise MemoryError('macOS RSS')
