"""Control for 'one arbitrary vector': two fixed vectors that are NOT proportional can still break rank = nu,
through Laplace expansion along both (their 2x2 minors on the columns the generic rows leave free)."""
import random, sys
sys.path.insert(0, '.')
from rankmatch import rank, nu, Q
rnd = random.Random(3)
f1 = [1, 1, 1, 0]; f2 = [1, 1, 2, 0]
g = [0, 0, rnd.randrange(1, Q), rnd.randrange(1, Q)]; h = [0, 0, rnd.randrange(1, Q), rnd.randrange(1, Q)]
X = [f1, f2, g, h]; S = [[u for u in range(4) if v[u]] for v in X]
print("two fixed, not proportional, + two generic on {2,3}: rank", rank(X, 4), "nu", nu(S))
X1 = [f1, g, h]; print("only one fixed vector (f1) + same generic: rank", rank(X1, 4), "nu", nu([[u for u in range(4) if v[u]] for v in X1]))
# random search: worlds with two fixed non-proportional vectors (weights 1,2) where some set breaks rank = nu
from rankmatch import mk
found = tot = 0
for t in range(400):
    n = rnd.randint(4, 6); V = [mk(rnd, n, rnd.sample(range(n), rnd.randint(1, 3))) for _ in range(rnd.randint(3, 6))]
    F = [mk(rnd, n, rnd.sample(range(n), rnd.randint(2, 3)), (1, 2)) for _ in range(2)]
    if rank(F, n) < 2: continue
    tot += 1; W = V + F; S = [[u for u in range(n) if v[u]] for v in W]
    if any(rank([W[i] for i in range(len(W)) if m >> i & 1], n) != nu([S[i] for i in range(len(W)) if m >> i & 1]) for m in range(1, 1 << len(W))): found += 1
print("worlds with two NON-proportional fixed vectors:", tot, "with some set rank != nu:", found)
