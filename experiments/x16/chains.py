"""Finite check of research/foundations/X16_POPULATIONS.md, Result 1. python chains.py
Items X = {0..n-1}; a surface is a permutation; a population is a vector of weights. For many (surfaces, populations): decide matching DIRECTLY (can equal items get equal descriptions and different items different ones?) and by the conditions of the note; they must agree.
Then look for cases that separate the three readers: P known / P unknown, two surfaces at once / P unknown, one surface alone."""
import itertools, random, sys
def run(n, cases):
    X = range(n); comp = lambda a, b: tuple(a[b[i]] for i in X); e = tuple(X)
    def inv(a): r = [0] * n; [r.__setitem__(a[i], i) for i in X]; return tuple(r)
    def push(s, P): r = [0] * n; [r.__setitem__(s[i], P[i]) for i in X]; return tuple(r)
    c = dict(cases=0, known=0, two=0, one=0, known_not_two=0, two_not_one=0); ex = {}
    for G, PP in cases:
        adm = {(P, Q, s) for P in PP for Q in PP for g in G for h in G for s in [comp(inv(h), g)] if push(s, P) == Q}; par = {}
        def find(a):
            par.setdefault(a, a)
            while par[a] != a: a = par[a]
            return a
        for P in PP:
            for x in X:
                for g in G[1:]: par[find((g[x], push(g, P)))] = find((G[0][x], push(G[0], P)))
        one = all(len({find((G[0][x], push(G[0], P))) for x in X}) == n for P in PP); chain = True          # direct, one-surface reader
        for P0 in PP:
            seen = {(P0, e)}; st = [(P0, e)]
            while st:
                P, q = st.pop()
                for A, B, s in adm:
                    for m in ([(B, comp(s, q))] if A == P else []) + ([(A, comp(inv(s), q))] if B == P else []):
                        if m not in seen: seen.add(m); st.append(m)
            chain &= all(q == e for P, q in seen if P == P0)
        D = {}; two = True          # direct, two-surface reader
        for P in PP:
            for g in G:
                for h in G:
                    for x in X: two &= D.setdefault((push(g, P), push(h, P), g[x]), h[x]) == h[x]
        uniq = all(len({s for A, B, s in adm if (A, B) == (P, Q)}) <= 1 for P in PP for Q in PP); known = all(not (A == B and s != e) for A, B, s in adm); kd = True
        for P in PP:
            D = {}
            for g in G:
                for h in G:
                    for x in X: kd &= D.setdefault((push(g, P), push(h, P), g[x]), h[x]) == h[x]
        assert one == chain and two == uniq and known == kd, (G, PP, one, chain, two, uniq, known, kd); assert (not one or two) and (not two or known)
        c['cases'] += 1; c['known'] += known; c['two'] += two; c['one'] += one; c['known_not_two'] += known and not two; c['two_not_one'] += two and not one
        for k, b in (('P known suffices, unknown P fails', known and not two), ('two surfaces suffice, one fails', two and not one)):
            if b and (k not in ex or len(G) + len(PP) < len(ex[k][0]) + len(ex[k][1])): ex[k] = (G, PP)
    print(f'n = {n}:', c); [print('  smallest found:', k, '| surfaces', g, '| populations', p) for k, (g, p) in ex.items()]
S3 = list(itertools.permutations(range(3))); P3 = sorted(set(itertools.permutations((1, 2, 3))) | set(itertools.permutations((1, 1, 2))) | {(1, 1, 1)})
run(3, ((list(G), list(PP)) for k in range(1, 7) for G in itertools.combinations(S3, k) for j in (1, 2, 3) for PP in itertools.combinations(P3, j)))
random.seed(0); S4 = list(itertools.permutations(range(4))); P4 = sorted(set(itertools.permutations((1, 1, 2, 2))) | set(itertools.permutations((1, 1, 1, 2))) | set(itertools.permutations((1, 1, 2, 3))) | {(1, 1, 1, 1)})
run(4, ((random.sample(S4, random.randint(2, 6)), random.sample(P4, random.randint(1, 4))) for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 60000)))
