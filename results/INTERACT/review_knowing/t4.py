import sys, collections, time; sys.dont_write_bytecode = True
from own import *; from t2 import leak, mat_port
b = lambda *a: sum(1 << i for i in a)
# control: leak() can report more than 4. 8 facts, F = all odd-even pairs except 18, but only the seven links i,i+1 get a sum
F = [b(i, j) for i in range(8) for j in range(i + 1, 8) if (j - i) % 2 and (i, j) != (0, 7)]; path = [[int(j in (i, i + 1)) for j in range(8)] + [1] for i in range(7)]
print("control: only the links are cheap: leak", leak(F, path, 8, 7), "| every pair of F has its own sum:", leak(F, [[int(K >> j & 1) for j in range(8)] + [1] for K in F], 8, 4), flush=True)
# dual Fano port with a = 2: every reading hidden behind a private unknown of its own; one more fact that appears in no reading
dual = [b(0,1,2), b(0,4,5), b(3,1,5), b(3,4,2)]; rows = []
for k, K in enumerate(dual):
    z = [int(j == k) for j in range(4)]; rows += [z + [K >> i & 1 for i in range(6)] + [0, 1], z + [0] * 8]
h = price(rows, 7); G = up(dual, 7); print("dual Fano, a = 2, a seventh fact in no reading: on F", {h[K] for K in G}, "outside", collections.Counter(h[K] for K in range(128) if K not in G), flush=True)
# general position except one middle set: has it a map?  6 facts in 3 dimensions, facts 0,1,2 in a plane, q outside
r = random.Random(3); v = [[r.randint(1, 10**6) for _ in range(3)] for _ in range(7)]; v[2] = [x + 2 * y for x, y in zip(v[0], v[1])]
def spans(K): A = [v[i] for i in range(6) if K >> i & 1]; return bool(A) and len(rref(A)[1]) == len(rref(A + [v[6]])[1])
print("one middle set missing:", [name(K, 6) for K in range(64) if spans(K) != (bin(K).count("1") >= 3)])
# ports over GF(2) and patterns next to them (one smallest set taken out or put in), 6 and 7 facts, sums with weights 1
t0 = time.time(); c = collections.Counter(); fb = {m: forbidden(m) for m in (6, 7)} if False else {6: forbidden(6)}
while time.time() - t0 < 70:
    m = 6; d = r.choice((3, 4)); cols = [[r.randrange(2) for _ in range(d)] for _ in range(m + 1)]
    if any(not any(x) for x in cols): continue
    M, V = mat_port(cols, 2, m)
    if len(M) < 3: continue
    M = list(M); k = r.choice((0, 1, 2))
    if k == 1: M.pop(r.randrange(len(M)))
    if k == 2: M = list(minimal(M + [r.randrange(1, 64)]))
    V = [[K >> i & 1 for i in range(m)] + [1] for K in M]; c[("forbidden minor" if bad_minor(M, m, fb[6]) else "matroid port", leak(M, V, m, 6))] += 1
print("6 facts, near binary ports, (kind, leak):", dict(sorted(c.items())))
