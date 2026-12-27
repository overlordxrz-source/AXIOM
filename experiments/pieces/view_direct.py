"""Same mixed worlds as view.py: can the view be READ OFF the observed changes instead of trying the list?  Every operation moves one hidden part, so all changes it makes point in one direction; three directions = three parts; turning them round gives the view.  Unit: one multiplication-and-addition on numbers = 1 sum.
python3 -B view_direct.py PRIME WORLDS PROBES_PER_OPERATION"""
import sys, random
p, W, K = map(int, sys.argv[1:4]); g, h = 3, 4; r = random.Random(f"direct {p} {K}"); n = 0
def inv(M):
    global n; A = [list(M[i]) + [int(i == j) for j in range(g)] for i in range(g)]
    for c in range(g):
        k = next((i for i in range(c, g) if A[i][c] % p), None)
        if k is None: return None
        A[c], A[k] = A[k], A[c]; q = pow(A[c][c], -1, p); A[c] = [x*q % p for x in A[c]]; n += 2*g
        for i in range(g):
            if i != c: q = A[i][c]; A[i] = [(x - q*y) % p for x, y in zip(A[i], A[c])]; n += 2*g
    return [row[g:] for row in A]
good = tot = false = 0
for w in range(2*W):
    mixed = w < W                                   # second half: control worlds, every operation moves all shown symbols by lot: there is no view to find
    while True:
        M = [[r.randrange(p) for _ in range(g)] for _ in range(g)]; N = inv(M)
        if N and all(sum(x != 0 for x in row) >= 2 for row in M + N): break
    f = [(q, r.sample(range(p), p)) for q in range(g) for _ in range(h)]; r.shuffle(f); n = 0; D = set(); per = []
    for q, t in f:
        S = set()
        for _ in range(K):
            u = r.randrange(p); k = (t[u] - u) % p; d = [k*M[i][q] % p for i in range(g)] if mixed else [r.randrange(p) for _ in range(g)]
            c = next((x for x in d if x), None)
            if c is None: continue
            i = pow(c, -1, p); S.add(tuple(x*i % p for x in d)); n += g
        per.append(S); D |= S
    ok = all(len(S) <= 1 for S in per) and len(D) == g and (V := inv([list(c) for c in zip(*D)])) is not None
    if mixed:
        good += ok and all(any(all((a[i]*b[j] - a[j]*b[i]) % p == 0 for i in range(g) for j in range(g)) for b in N) for a in V); tot += n
    else: false += bool(ok)
print(f"{p} symbols, {K} probes an operation: view read off rightly in {good} of {W} mixed worlds, {tot/W:.0f} sums on {len(f)*K} probes; claimed in {false} of {W} worlds without parts")
