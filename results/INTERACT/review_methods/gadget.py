"""reviewer's counterexample to 'the twin is worth exactly what appearance shows': a broom whose places all look alike (p = L),
plus two readings A, B on {y_1..y_L, g}. In the twin, B = lam*A + c*e_{y_l} at the live place l, so x0 lies in cl{A, B, r_l} and in no cl{A, B, r_k}, k != l
(a matroid property). A solver with the twin inspects A and B, finds the one k with e_{y_k} in span(A, B), then inspects r_k, s_k: 4 inspections.
Unknowns: 0 = x0, 1..L = y_i, L+1 = g. Readings: r_i, s_i for i = 0..L-1 (indices 2i, 2i+1), then A = 2L, B = 2L+1."""
import random, itertools, sys
from lin import reduce_rows, in_span, rank, price
P = 1000003; rr = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
nz = lambda: rr.randrange(1, P)
def world(L, live, pattern):
    N = L + 2; R = []
    for i in range(L):
        a = [0] * N; a[0] = nz(); a[1 + i] = nz(); R.append(a)
        if i == live:
            while True:
                b = [0] * N; b[0] = nz(); b[1 + i] = nz()
                if (a[0] * b[1 + i] - a[1 + i] * b[0]) % P: break
        else:
            m = nz(); b = [x * m % P for x in a]
        R.append(b)
    A = [0] + [nz() for _ in range(L + 1)]
    if pattern is None: B = [0] + [nz() for _ in range(L + 1)]
    else:
        lam = nz()
        while True:
            c = nz(); B = [x * lam % P for x in A]; B[1 + pattern] = (B[1 + pattern] + c) % P
            if B[1 + pattern]: break
    R += [A, B]; return R, [1] + [0] * (N - 1)
def appearance_orbit(L, live):
    """all permutations of unknowns that fix x0 and keep the multiset of reading supports; images of the support pair of the live place"""
    sup = lambda S: tuple(sorted(S))
    base = sorted([sup([0, 1 + i]) for i in range(L) for _ in range(2)] + [sup(range(1, L + 2))] * 2)
    imgs = set()
    for perm in itertools.permutations(range(1, L + 2)):
        pi = {0: 0, **{j + 1: perm[j] for j in range(L + 1)}}
        if sorted(sup([pi[x] for x in s]) for s in base) == base: imgs.add(pi[1 + live])
    return len(imgs)
def decode(R, L):
    B = reduce_rows([R[2 * L], R[2 * L + 1]], P); N = L + 2
    return [k for k in range(L) if in_span(B, [1 if j == 1 + k else 0 for j in range(N)], P)]
def matroid_equal(R1, R2, q, L, sigma):
    """rank of every subset of the elements of world 2 equals the rank of its preimage under sigma in world 1"""
    E1 = R1 + [q]; E2 = R2 + [q]; n = len(E1)
    m = {}
    for i in range(L): m[2 * i] = 2 * sigma[i]; m[2 * i + 1] = 2 * sigma[i] + 1
    m[2 * L] = 2 * L; m[2 * L + 1] = 2 * L + 1; m[n - 1] = n - 1
    for k in range(1, n + 1):
        for S in itertools.combinations(range(n), k):
            if rank([E1[i] for i in S], P) != rank([E2[m[i]] for i in S], P): return False
    return True
c = dict(L_tested=[], p_equals_L=0, matroid_equal=0, f2_unique_live=0, three_plan_AB_r=0, decode_ok=0, generic_decode_empty=0, trials=0)
for L in (3, 4):
    l1 = rr.randrange(L); c["p_equals_L"] += appearance_orbit(L, l1) == L
for t in range(40):
    L = rr.choice([3, 4]); l1 = rr.randrange(L); sigma = list(range(L)); rr.shuffle(sigma); l2 = sigma[l1]
    R1, q = world(L, l1, l1); R2, _ = world(L, l2, l2); c["trials"] += 1
    c["matroid_equal"] += matroid_equal(R1, R2, q, L, sigma)
    f, plans = price(R2, [q], [], P, cap=2); c["f2_unique_live"] += f == 2 and plans == [(2 * l2, 2 * l2 + 1)]
    c["three_plan_AB_r"] += in_span(reduce_rows([R2[2 * L], R2[2 * L + 1], R2[2 * l2]], P), q, P)
    c["decode_ok"] += decode(R2, L) == [l2]
    G, _ = world(L, l2, None); c["generic_decode_empty"] += decode(G, L) == []
c["L_tested"] = [3, 4]
print("large prime:", c)
# larger L: decoding and price only (no full matroid comparison)
ok = 0
for L in (8, 16, 32):
    for t in range(20):
        l2 = rr.randrange(L); R2, q = world(L, l2, l2); ok += decode(R2, L) == [l2]
print("decoding for L = 8, 16, 32 (60 worlds):", ok, "right")
