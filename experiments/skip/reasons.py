"""What does a skip depend on?  All sets S of allowed settings with n = 3 and 4 yes/no things (constant things allowed).  Exploratory check of four claims, each "if and only if":
 majority: every answer that follows, follows already from at most ONE earlier answer
 sum of three: WHICH questions can be skipped depends only on which were asked, never on the answers
 smaller: a yes that follows, follows from earlier yeses alone; a no that follows needs at most one earlier no      larger: the mirror image
python3 reasons.py N"""
import itertools as I, sys
n = int(sys.argv[1]); T = list(I.product((0, 1), repeat=n)); full = (1 << len(T)) - 1; lit = {(i, v): sum(1 << k for k, t in enumerate(T) if t[i] == v) for i in range(n) for v in (0, 1)}
parts = [tuple((i, v) for i, v in enumerate(p) if v is not None) for p in I.product((0, 1, None), repeat=n)]
masks = {}
for p in parts:
    m = full
    for x in p: m &= lit[x]
    masks[p] = m
idx = {t: k for k, t in enumerate(T)}; mn = [[idx[tuple(map(min, a, b))] for b in T] for a in T]; mx = [[idx[tuple(map(max, a, b))] for b in T] for a in T]
maj = {(a, b, c): idx[tuple(int(x + y + z > 1) for x, y, z in zip(T[a], T[b], T[c]))] for a, b, c in I.combinations(range(len(T)), 3)}; xor = {(a, b, c): idx[tuple(x ^ y ^ z for x, y, z in zip(T[a], T[b], T[c]))] for a, b, c in I.combinations(range(len(T)), 3)}
wrong = dict(majority=0, sums=0, smaller=0, larger=0); held = dict(wrong); N = 0
for S in range(1, full + 1):
    N += 1; e = [k for k in range(len(T)) if S >> k & 1]; inS = lambda k: S >> k & 1
    build = dict(smaller=all(inS(mn[a][b]) for a, b in I.combinations(e, 2)), larger=all(inS(mx[a][b]) for a, b in I.combinations(e, 2)), majority=all(inS(maj[q]) for q in I.combinations(e, 3)), sums=all(inS(xor[q]) for q in I.combinations(e, 3)))
    follows = {}                                             # (known, q) -> value that follows
    free = set()
    for p in parts:
        s = S & masks[p]
        if not s: continue
        asked = {i for i, _ in p}
        for q in range(n):
            if q in asked: continue
            o = s & lit[q, 1]
            if o == 0: follows[p, q] = 0
            elif o == s: follows[p, q] = 1
            else: free.add((tuple(sorted(asked)), q))
    one = yes = no = True
    for (p, q), v in follows.items():
        if len(p) > 1 and not any(follows.get(((x,), q)) == v for x in p) and ((), q) not in follows: one = False
        small = [r for k in range(len(p) + 1) for r in I.combinations(p, k) if follows.get((r, q)) == v]
        ones = lambda r: sum(x[1] for x in r)
        if not any((ones(r) == len(r)) if v else (len(r) - ones(r) <= 1) for r in small): yes = False
        if not any((ones(r) == 0) if not v else (ones(r) <= 1) for r in small): no = False
    shape = dict(majority=one, sums=not any((tuple(sorted(i for i, _ in p)), q) in free for p, q in follows), smaller=yes, larger=no)
    for k in shape: wrong[k] += shape[k] != build[k]; held[k] += build[k]
print("things", n, "sets", N, "| sets kept by each", held, "| sets where claim and build disagree", wrong)
