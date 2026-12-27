"""Clues that help only together: exact checks and draws for research/foundations/H1/CLUES_TOGETHER.md.   python3 joint.py cover|hinge|pairs|chain|jump"""
import sys, itertools as it, random, math; from fractions import Fraction as F; import numpy as np
def parts(n):
    """all partitions of range(n) as tuples of labels"""
    def go(i, a, k):
        if i == n: yield tuple(a); return
        for c in range(k + 1): yield from go(i + 1, a + [c], max(k, c + 1))
    yield from go(0, [], 0)
def meet(*A): return tuple(zip(*A))
def cell(S, p, c, last):
    """least expected price of finding the answer inside S by checking one after another (every order tried).  last: the only one left needs no check"""
    b = None
    for o in it.permutations(S):
        t = s = 0
        for i, x in enumerate(o):
            if not (last and i == len(o) - 1): s += c[x]
            t += p[x]*s
        b = t if b is None or t < b else b
    return b
def cost(lab, p, c, last, mem):
    D = {}
    for i, l in enumerate(lab): D.setdefault(l, []).append(i)
    t = 0
    for S in map(tuple, D.values()):
        if S not in mem: mem[S] = cell(S, p, c, last)
        t += mem[S]
    return t
def cover():
    r = random.Random(1); pairs = trip = bad = badf = 0; best = {False: (F(-9),), True: (F(-9),)}; over = 0
    for n in (2, 3, 4, 5):
        W = [([F(1, n)]*n, [F(1)]*n)] + [([F(x, sum(q)) for x in q], [F(r.randint(1, 9)) for _ in range(n)] if z % 2 else [F(1)]*n) for z in range(12 if n < 5 else 5) for q in [[r.choice((1, 2, 3, 5, 8, 20, 50)) for _ in range(n)]]]
        L = list(parts(n))
        for w, (p, c) in enumerate(W):
            for last in (False, True):
                mem = {}; f = {a: cost(a, p, c, last, mem) for a in L}; z = f[(0,)*n]; top = max(c)
                for a, b in it.combinations_with_replacement(L, 2):
                    ab = cost(meet(a, b), p, c, last, mem); syn = (z - ab) - (z - f[a]) - (z - f[b]); pairs += 1
                    if not last:
                        bad += syn > 0; g = sum(p[i]*c[i] for i in range(n)) + sum(min(p[i]*c[j], p[j]*c[i]) for i in range(n) for j in range(i) if a[i] == a[j]); badf += g != f[a]
                    else: over += syn > top
                    if syn/top > best[last][0]: best[last] = (syn/top, n, a, b, [str(x) for x in p], [str(x) for x in c])
                if n <= 4 and not last:
                    for a, b, x in it.product(L, repeat=3): trip += 1; bad += cost(meet(a, x), p, c, last, mem) - f[a] > cost(meet(a, b, x), p, c, last, mem) - cost(meet(a, b), p, c, last, mem)
    print(f"every answer checked: {pairs//2} pairs of clues and {trip} triples, {bad} in which a clue is worth more in company; formula against trying every order: {badf} differ")
    print("largest surplus of two clues together over the sum of each alone, in dearest checks:"); print("   every answer checked       ", float(best[False][0])); print("   last one left needs no check", round(float(best[True][0]), 4), best[True][1:]); print("   surplus above one check:", over)
def hinge():
    """a clue that speaks of a quantity u which is not the answer; y and u each one of n"""
    n = 6; S = [(y, u) for y in range(n) for u in range(n)]
    def c(g):
        D = {}
        for s in S: D.setdefault(g(s), []).append(s[0])
        return sum(sum((k + 1)*q for k, q in enumerate(sorted((v.count(y) for y in set(v)), reverse=True))) for v in D.values())/len(S)
    for w, g in (("nothing", lambda s: 0), ("A: y + u", lambda s: (s[0] + s[1]) % n), ("B: u", lambda s: s[1]), ("both", lambda s: s)): print(f"   {w:10s} checks {c(g):.2f}")
    S[:] = [(y, u) for y in range(n) for u in range(2*n)]; A = lambda s: s[0] if s[1] < n else s[1] - n
    for w, g in (("nothing", lambda s: 0), ("a note that is right in half the cases", A), ("is the note right?", lambda s: s[1] < n), ("both", lambda s: (A(s), s[1] < n))): print(f"   {w:40s} checks {c(g):.2f}")
def rank(M, N):
    """best order after all M joins: answers named most often first; mean place of the true one (counts taken as independent)"""
    def pois(l, k): return math.exp(-l + k*math.log(l) - math.lgamma(k + 1)) if l > 0 else float(k == 0)
    l = M/N; K = int(l + 12*math.sqrt(l) + 12); q = [pois(l, k) for k in range(K)]; up = [sum(q[k + 1:]) for k in range(K)]; return 1 + (N - 1)*sum(q[k - 1]*(up[k] + q[k]/2) for k in range(1, K))
def pairs():
    g = np.random.default_rng(2); print("one true pair among m x m; every wrong pair names an answer by lot; mean checks until the true answer")
    print("    N     m   pairs/N   no shelf   best order after all joins: formula, by lot")
    for N in (100, 1000):
        for m in (3, 10, 32, 100, 316):
            R = []
            for _ in range(3000 if m < 100 else 400):
                y, u = g.integers(N), g.integers(N); a, b = g.integers(0, N, m), g.integers(0, N, m); a[0], b[0] = (y + u) % N, u; t = np.zeros(N)
                for x in b: np.add.at(t, (a - x) % N, 1)
                R.append(1 + (t > t[y]).sum() + ((t == t[y]).sum() - 1)/2)
            print(f"{N:5d} {m:5d} {m*m/N:9.2f} {(N + 1)/2:10.1f} {rank(m*m, N):20.1f} {np.mean(R):12.1f} +- {2*np.std(R)/len(R)**.5:.1f}")
    print("\nbill with N = 1000, a check 1, looking at a note .1, joining two .01 (cheapest of: try answers; join and check one by one; join all, best order)")
    print("    m each | hinge hidden | hinge seen, 10 values | 100 values | 10,000 values   (no shelf 500.5)"); N = 1000
    for m in (3, 10, 30, 100, 300, 1000, 3000):
        o = []
        for U in (1, 10, 100, 10000): M = 1 + (m*m - 1)/U; o.append(2*m*.1 + min((M + 1)/2*1.01, M*.01 + rank(M, N) if M > 2 else 9e9))
        print(f"{m:9d}  | " + "  | ".join(f"{x:9.1f}" for x in o))
def chain():
    g = np.random.default_rng(3); print("a chain of k notes among m; the finder lets a wrong next note through with share e.  Wrong whole chains to be tried: formula, by lot; and if every step can be checked by itself")
    for em in (.5, .9, 1.1, 2, 5):
        for k in (2, 4, 8):
            R = []
            for _ in range(4000 if em < 3 else 300):
                bad = 0
                for i in range(k): bad = g.poisson(em*(bad + 1))
                R.append(bad)
            print(f"   e*m {em:3.1f}  k {k}: {sum(em**s for s in range(1, k + 1)):12.1f} {np.mean(R):12.1f}   | {k*em:5.1f}")
def level(c, s, a):
    x = s
    for _ in range(200000):
        z = 1 - (1 - s)*math.exp(-c*x**a)
        if abs(z - x) < 1e-13: break
        x = z
    return x
def jump():
    g = np.random.default_rng(4); n = 20000; s = .05
    def play(c, a):
        E = g.integers(0, n, (int(c*n), a + 1)); known = g.random(n) < s
        while True:
            new = E[known[E[:, :a]].all(1), a]; k = known.sum(); known[new] = True
            if known.sum() == k: return known.mean()
    for a, C in ((1, (.5, .9, 1, 1.5, 3)), (2, (1, 2, 3, 3.5, 3.8, 3.9, 4, 4.1, 4.2, 4.5, 5, 6))): print(f"notes that need {a} known thing{'s' if a > 1 else ''}, {s:.0%} known at the start: share known at the end (formula, by lot)"); print("   " + "  ".join(f"{c}: {level(c, s, a):.3f} {play(c, a):.3f}" for c in C))
    X = np.linspace(s + 1e-6, .9999, 400000); print("the jump, two-premise notes: known at the start | notes per thing | share before, after")
    for s0 in (.01, .02, .05, .1, .15, .17):
        X = np.linspace(s0 + 1e-7, .99999, 800000); c = np.log((1 - s0)/(1 - X))/X**2; i = next(k for k in range(1, len(X)) if c[k] < c[k - 1]) - 1; print(f"   {s0:.2f} | {c[i]:.3f} | {X[i]:.3f}, {level(c[i]*1.0005, s0, 2):.3f}")
    print("   no jump from", 1 - math.exp(.5)/2, "on (1 - sqrt(e)/2)")
if __name__ == "__main__": dict(cover=cover, hinge=hinge, pairs=pairs, chain=chain, jump=jump)[sys.argv[1]]()
