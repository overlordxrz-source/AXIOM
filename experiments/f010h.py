"""F010h: exact worst regret when only a subset J of raw prices is known. Prices minus 1 in [0,1]; JSON."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
import json, random
from experiments.f010c import lam, worst


def fibre(n, J, vals):
    """Vertices of {sorted completions}: each run of missing prices between known bounds is a step vector."""
    known, pts = dict(zip(J, vals)), [[]]
    i = 0
    while i < n:
        if i in known: pts = [p+[known[i]] for p in pts]; i += 1; continue
        j = i
        while j < n and j not in known: j += 1
        lo = known[i-1] if i else Q(0); hi = known[j] if j < n else Q(1)
        pts = [p+[lo]*(j-i-r)+[hi]*r for p in pts for r in range(j-i+1)]; i = j
    return [[1+x for x in p] for p in pts]


def main():
    rng, out, bad = random.Random(808), {}, []
    for n in range(2, 8):
        L = lam(n)
        for k in range(1, n):
            M = 2**(k+2); W = sum(L[k:]); W1 = W-L[k]; U = 1/(M+1/W); V = 1/(3*M-8+1/W); best = {}
            for J in combinations(range(n), k):
                if J == tuple(range(k)):
                    v = worst(fibre(n, J, [Q(0)]*k), L)
                    r = max(worst(fibre(n, J, sorted(Q(rng.randrange(100), 99) for _ in J)), L) for _ in range(25))
                    if v != U or r > U: bad.append((n, k, 'U1'))
                    if W1 and v == 1/(M+1/W1): bad.append((n, k, 'control'))
                else:
                    m = next(i for i in range(n) if i not in J)
                    best[str(J)] = v2 = worst(fibre(n, J, [Q(0) if j < m else Q(1) for j in J]), L)
                    if v2 < Q(1, M): bad.append((n, k, J, 'U2'))
            if k+1 < n:
                U2 = 1/(2*M+1/W1)
                if (V < U2) != (M-8 > 1/W1-1/W): bad.append((n, k, 'U3'))
            out[f'{n},{k}'] = dict(U=str(U), V=str(V), advantage=float(U/V), next_best_choice=float(min(best.values())) if best else None)
    print(json.dumps(dict(violations=bad, pairs=len(out), max_advantage=max(v['advantage'] for v in out.values()), detail=out), indent=1))


if __name__ == '__main__':
    main()
