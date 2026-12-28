"""knowing_more.py: 1 five facts: do the patterns found with vectors, moved by all renamings of the facts, give every pattern the axioms allow?
2 Theorem 5 of KNOWING.md on worlds by lot: the nested ports G_j built from the plans; h <= h' < (m+1)^2 h ?
3 how many tested sets are needed to foretell the rest: 5 facts, a pattern drawn by lot among the ports, t sets shown; share of the other sets whose answer is then forced by "more facts never hurt" alone, and by the port law"""
import itertools, random, time
from knowing import *
r = random.Random(4); t0 = time.time(); m = 5; A = patterns(m); ports = {F for F in A if port_by_axioms(F, m)}; lot = ports_by_lot(m, 40000, r)
mv = lambda s, p: sum(1 << p[i] for i in range(m) if s >> i & 1); allp = {tuple(sorted(mv(s, p) for s in F)) for F in lot for p in itertools.permutations(range(m))}
print(f"1  five facts: {len(ports)} allowed by the axioms, {len(lot)} found by lot, {len(allp)} after renaming, the same set: {allp == ports}", flush=True)
up = lambda F, m: sum(1 << K for K in range(1 << m) if any(s & K == s for s in F)); full = [up(F, m) for F in A]; pp = [up(F, m) for F in ports]
for shown in (4, 8, 12, 16):
    mono = law = tot = 0
    for _ in range(150):
        T = r.choice(pp); S = r.sample(range(1, 32), shown); mask = sum(1 << K for K in S); rest = [K for K in range(1, 32) if K not in S]
        for which, C in ((0, full), (1, pp)):
            fit = [x for x in C if (x ^ T) & mask == 0]; a = o = fit[0]
            for x in fit: a &= x; o |= x
            sure = sum(1 for K in rest if (a >> K & 1) == (o >> K & 1))
            if which: law += sure
            else: mono += sure
        tot += len(rest)
    print(f"3  {shown} of 31 sets shown: forced for {mono / tot:.2f} of the others by 'more never hurts', {law / tot:.2f} by the port law", flush=True)
c = dict(worlds=0, sets=0, wrong=0, exact=0); k = 4
while c["worlds"] < 300 and time.time() - t0 < 60:
    N = k + 1 + r.randint(0, 3); rows = []
    for _ in range(r.randint(4, 8)): x = [0] * N; [x.__setitem__(j, r.choice((1, 1, 2, P - 1))) for j in r.sample(range(N), r.randint(2, 3))]; rows.append(x)
    v = [10 ** 9 if x is None else x for x in prices(rows, k, N)]
    if min(v) == 10 ** 9: continue
    H = max(x for x in v if x < 10 ** 9); est = [10 ** 9] * 16; a = 1
    while True:                                   # the plans of the smallest sets of price <= a, and what they say about q and the facts alone
        W0 = []
        for K in range(16):
            if v[K] <= a:
                for S in itertools.combinations(rows, v[K]):
                    B = rank_basis([[x[j] for j in list(range(k + 1, N)) + list(range(k + 1))] for x in S]); low = [b[N - k - 1:] for p, b in B.items() if p >= N - k - 1]; un = [[int(j == i) for j in range(k + 1)] for i in range(k) if K >> i & 1]
                    if inspan(rank_basis(low + un), [0] * k + [1]):
                        D = rank_basis([[x[j] for j in [c for c in range(k) if not K >> c & 1] + [k] + [c for c in range(k) if K >> c & 1]] for x in low]); z = k - n1(K); y = D.get(z); o = [c for c in range(k) if not K >> c & 1] + [k] + [c for c in range(k) if K >> c & 1]; W0.append([y[o.index(j)] for j in range(k + 1)]); break
        for K in range(16):
            if est[K] == 10 ** 9 and inspan(rank_basis(W0 + [[int(j == i) for j in range(k + 1)] for i in range(k) if K >> i & 1]), [0] * k + [1]): est[K] = (k + 1) * a
        if a >= H: break
        a *= k + 1
    c["worlds"] += 1
    for K in range(16): c["sets"] += 1; c["wrong"] += not (v[K] == est[K] == 10 ** 9 or v[K] <= est[K] < 25 * v[K]); c["exact"] += v[K] == est[K]
print("2 ", c, f"{time.time() - t0:.0f} s")
