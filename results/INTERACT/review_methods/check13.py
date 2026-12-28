"""reviewer's checks of Theorem 13 (c), (d) with known facts, the appearance sentence after (d), and 13(b) with restricted asks"""
import random, itertools, sys
from lin import price, rank, reduce_rows
P = 1000003
r = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
def sparse(N, cols): v = [0] * N; [v.__setitem__(j, r.randrange(1, P)) for j in cols]; return v
def rnd(N, k): return sparse(N, r.sample(range(N), k))
mul = lambda v, T: [sum(v[k] * T[k][j] for k in range(len(v))) % P for j in range(len(T[0]))]
c = dict(worlds13c=0, prices=0, differ=0, worlds13d=0, add_checks=0, add_fail=0, cross_worlds=0, cross_checks=0, cross_fail=0)
# 13(c) with facts: all A subsets of 3 questions, all K subsets of 3 facts
while c["worlds13c"] < 150:
    N = r.randint(4, 6); R = [rnd(N, r.choice([1, 2, 3])) for _ in range(r.randint(N - 1, N + 2))]
    Q = [rnd(N, r.choice([1, 2, 3])) for _ in range(3)]; K = [rnd(N, r.choice([1, 2])) for _ in range(3)]
    T = [[r.randrange(P) for _ in range(N)] for _ in range(N)]
    if rank(T, P) < N: continue
    c["worlds13c"] += 1; R2, Q2, K2 = ([mul(v, T) for v in X] for X in (R, Q, K))
    for a in range(1, 4):
        for A in itertools.combinations(range(3), a):
            for k in range(0, 4):
                for Ks in itertools.combinations(range(3), k):
                    f1 = price(R, [Q[i] for i in A], [K[i] for i in Ks], P)[0]; f2 = price(R2, [Q2[i] for i in A], [K2[i] for i in Ks], P)[0]
                    c["prices"] += 1; c["differ"] += f1 != f2
# 13(d) with facts on each side (facts inside one block), and a control with facts that cross
def block_world(n1, n2, cross):
    W = n1 + n2; L = lambda cols: sparse(W, cols)
    R = [L(r.sample(range(n1), r.choice([1, 2]))) for _ in range(n1 + 1)] + [L([n1 + j for j in r.sample(range(n2), r.choice([1, 2]))]) for _ in range(n2 + 1)]
    q1 = L(r.sample(range(n1), r.choice([1, 2]))); q2 = L([n1 + j for j in r.sample(range(n2), r.choice([1, 2]))])
    if cross: K = [L([r.randrange(n1), n1 + r.randrange(n2)]) for _ in range(2)]
    else: K = [L(r.sample(range(n1), 1)), L([n1 + r.randrange(n2)])]
    return R, q1, q2, K
for cross in (False, True):
    done = 0
    while done < 150:
        R, q1, q2, K = block_world(r.randint(2, 4), r.randint(2, 4), cross); ok = True; res = []
        for k in range(0, 3):
            for Ks in itertools.combinations(K, k):
                f1, f2, f12 = (price(R, qs, Ks, P)[0] for qs in ([q1], [q2], [q1, q2]))
                if None in (f1, f2): continue
                res.append(f12 != f1 + f2)
        if not res: continue
        done += 1
        if cross: c["cross_worlds"] += 1; c["cross_checks"] += len(res); c["cross_fail"] += sum(res)
        else: c["worlds13d"] += 1; c["add_checks"] += len(res); c["add_fail"] += sum(res)
print("13(c),(d) with facts:", c)
# the sentence after 13(d): "no reading contains unknowns of both" is not enough when a known fact crosses
x, u, y, v = range(4); e = lambda *cs: [1 if j in cs else 0 for j in range(4)]
R = [e(x, u), e(u), e(y, v), e(v)]; k = [e(u, v)]
print("crossing fact u+v, readings x+u, u, y+v, v:  f(x|k), f(y|k), f(x,y|k) =", price(R, [e(x)], k, P)[0], price(R, [e(y)], k, P)[0], price(R, [e(x), e(y)], k, P)[0],
      "; without the fact:", price(R, [e(x)], [], P)[0], price(R, [e(y)], [], P)[0], price(R, [e(x), e(y)], [], P)[0])
# 13(b) if only the designated question may be asked: same prices for q, different matroids
R1 = [[1, 0, 0], [0, 1, 0], [0, 2, 0]]; R2 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]; q = [1, 0, 0]
print("13(b) restricted asks: f(q) in world 1, 2 =", price(R1, [q], [], P)[0], price(R2, [q], [], P)[0], "; rank of readings 2 and 3:", rank(R1[1:], P), rank(R2[1:], P))
