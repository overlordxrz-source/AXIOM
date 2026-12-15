"""Post hoc attack. Report all deviations, including stronger inequalities."""
from experiments.f010 import solve, Q, combinations
from collections import Counter


def regret(a, t, j):
    seq = a[:j]+(t,)+a[j:]
    return sum(Q(u-v, 2**i) for i,(u,v) in enumerate(zip(seq,sorted(seq)),1))


if __name__ == '__main__':
    counts = Counter()
    for n in range(1,5):
        for a,b in combinations(combinations(range(5,10),n),2):
            for i,(x,y) in enumerate(zip(a,b),1):
                if x == y:
                    continue
                t = Q(x+y,2)
                p,q = a+(t,5),b+(t,5)
                total = solve(tuple(u+v for u,v in zip(p,q)))[0]-solve(p)[0]-solve(q)[0]
                worst = min(max(regret(z,t,j) for z in (a,b)) for j in range(n+1))
                target = Q(abs(x-y), 2**(i+2))
                key = tuple('equal' if v == target else 'below' if v < target else 'above' for v in (total,worst))
                if key not in counts:
                    print(key,a,b,i,total,worst,target)
                counts[key] += 1
    print(counts)
