"""knowing.py M WORLDS SEED     which sets of KNOWN FACTS can make one question cheap?   (exact; ranks modulo a large prime, patterns by set operations)
World of INTERACTING_QUESTIONS.md, one question q, M facts x1..xM (unknown numbers). h(K) = fewest readings from which q follows when the facts in K are known. Pattern F = the sets K that make q cheap.
A pattern is a PORT if there are vectors v_q, v_1..v_M with: v_q in span(v_i, i in K) exactly for K in F. Claims (Theorem 4 of KNOWING.md):
 (a) port: some world has h = 1 on F and q never found outside F;  (b) no port: whenever h <= a on F, some K outside F has h(K) <= min(number of smallest sets of F, M + 1) * a.
1 count the patterns that are ports, two ways: matroid axioms (M <= 5: every matroid on at most 6 things has real vectors), and vectors drawn by lot (can only find fewer)
2 build the world of (a) for every port found by vectors, compute h for all K
3 worlds by lot: is (b) ever broken, how often is it about something?
4 the two-set law: A and B cheap (a), i in both: then A+B without i costs <= 2a, or every fact in exactly one of A, B can be got from the others of those for <= 2a"""
import itertools, random, sys, time
from realize import P, rank_basis
n1 = lambda x: bin(x).count("1")
def patterns(m):
    """all families closed upward, without the empty set, not empty; as sorted tuples of their smallest sets"""
    full = 1 << m; out = {frozenset()}                      # antichains, grown set by set
    for s in range(1, full):
        out |= {A | {s} for A in out if all(s & t != s and s & t != t for t in A)}
    return [tuple(sorted(A)) for A in out if A]
def port_by_axioms(M, m):
    """Lehman: the circuits through q fix the rest. Candidate circuits: q+A (A smallest set) and the smallest nonempty (A|B) minus the common part of all smallest sets inside A|B. Port exactly if these obey the circuit rules."""
    q = 1 << m; D = set()
    for a, b in itertools.combinations(M, 2):
        u = a | b; c = u
        for s in M:
            if s & u == s: c &= s
        if u & ~c: D.add(u & ~c)
    D = {d for d in D if not any(e != d and e & d == e for e in D)}; C = [q | a for a in M] + list(D)
    if any(a != b and a & b == a for a in C for b in C): return False
    for a, b in itertools.combinations(C, 2):
        for i in range(m + 1):
            if a >> i & 1 and b >> i & 1 and not any(c & ~((a | b) & ~(1 << i)) == 0 for c in C): return False
    return True
def inspan(B, v):
    v = list(v)
    for p, b in B.items():
        if v[p]: c = v[p]; v = [(x - c * y) % P for x, y in zip(v, b)]
    return not any(v)
def port_of(V, m):
    """smallest sets K with V[m] in span V[K]"""
    out = []
    for K in sorted(range(1 << m), key=n1):
        if any(s & K == s for s in out): continue
        if inspan(rank_basis([V[i] for i in range(m) if K >> i & 1]), V[m]): out.append(K)
    return tuple(sorted(out))
def ports_by_lot(m, draws, r):
    found = {}
    for _ in range(draws):
        d = r.randint(1, m); V = [[r.choice((0, 0, 1, 1, -1, 2)) % P for _ in range(d)] for _ in range(m + 1)]
        if not any(V[m]): continue
        F = port_of(V, m)
        if F and F not in found: found[F] = V
    return found
def prices(rows, m, w):
    """h(K) for all K by all sets of readings; unknowns 0..m-1 = facts, m = q"""
    h = [None] * (1 << m); q = [int(c == m) for c in range(w)]
    for s in range(len(rows) + 1):
        for S in itertools.combinations(rows, s):
            for K in range(1 << m):
                if h[K] is None or h[K] > s:
                    keep = [c for c in range(w) if not (c < m and K >> c & 1)]
                    if inspan(rank_basis([[x[c] for c in keep] for x in S]), [q[c] for c in keep]): h[K] = s
        if None not in h: break
    return h
def build(F, V, m):
    """world (a): for every smallest set A one reading q - sum c_i x_i with v_q = sum c_i v_i"""
    rows = []
    for A in F:
        idx = [i for i in range(m) if A >> i & 1]; d = len(V[0]); M = [[V[i][r] for i in idx] + [V[m][r]] for r in range(d)]; B = rank_basis(M); row = [0] * (m + 1); row[m] = 1
        for p, b in B.items(): row[idx[p]] = -b[-1] % P
        rows.append(row)
    return rows
def broken(v, a, F, k):
    return min(x for x in v if x > a) > min(len(F), k + 1) * a
def from_others(rows, K, j, m, w, s):
    keep = [c for c in range(w) if not (c < m and K >> c & 1)]
    return any(inspan(rank_basis([[x[c] for c in keep] for x in S]), [int(c == j) for c in keep]) for S in itertools.combinations(rows, s))
if __name__ == "__main__":
    m, worlds, seed = map(int, sys.argv[1:4]); r = random.Random(seed); t = time.time(); isport = {}
    for k in range(2, m + 1):
        A = patterns(k); p = {F for F in A if port_by_axioms(F, k)}; isport[k] = p; lot = ports_by_lot(k, {2: 300, 3: 3000, 4: 30000, 5: 60000}[k], r)
        print(f"1  {k} facts: {len(A)} patterns, {len(p)} are ports by the axioms, {len(lot)} found with vectors by lot, of these not allowed by the axioms: {len(set(lot) - p)}", flush=True)
        if k == 3: print("   patterns over 3 facts that are no port:", [[format(s, "03b") for s in F] for F in A if F not in p])
        if k == 4:
            bad = 0
            for F, V in lot.items():
                h = prices(build(F, V, k), k, k + 1); bad += any((h[K] != 1) if any(s & K == s for s in F) else (h[K] is not None) for K in range(1 << k))
            print(f"2  worlds built for the {len(lot)} ports over 4 facts: {bad} with other prices than 1 (cheap sets) and never (the rest)", flush=True)
    c = dict(worlds=0, thresholds=0, no_port=0, broken=0, reached=0, pairs=0, pair_union_helps=0, pair_tied=0, pair_broken=0); k = min(m, 4)
    while c["worlds"] < worlds and time.time() - t < 50:
        N = k + 1 + r.randint(0, 2); R = r.randint(3, 7); W = r.randint(2, 3); rows = []
        for _ in range(R):
            x = [0] * N; [x.__setitem__(j, r.choice((1, 1, 1, 2, P - 1))) for j in r.sample(range(N), W)]; rows.append(x)
        h = prices(rows, k, N); c["worlds"] += 1; v = [99 if x is None else x for x in h]
        if h[0] == 0: continue
        for a in sorted({x for x in v if x < 99 and x < v[0]}):
            F = tuple(s for s in range(1 << k) if v[s] <= a and not any(v[s & ~(1 << i)] <= a for i in range(k) if s >> i & 1)); c["thresholds"] += 1
            if F in isport[k]: continue
            c["no_port"] += 1; nxt = min(x for x in v if x > a); c["broken"] += broken(v, a, F, k); c["reached"] += nxt == min(len(F), k + 1) * a
            for A, B in itertools.combinations(F, 2):
                for i in range(k):
                    if A >> i & 1 and B >> i & 1: 
                        c["pairs"] += 1; good = v[(A | B) & ~(1 << i)] <= 2 * a; c["pair_union_helps"] += good
                        if not good: D = A ^ B; tied = all(any(from_others(rows, D & ~(1 << j), j, k, N, s) for s in range(2 * a + 1)) for j in range(k) if D >> j & 1); c["pair_tied"] += tied; c["pair_broken"] += not tied
    P4 = (3, 6, 12); print("   control: the pattern 12, 23, 34 is refused as a port:", P4 not in isport[4] if m >= 4 else None, "| price 1 on it and 4 elsewhere breaks (b):", broken([1 if any(s & K == s for s in P4) else 4 for K in range(16)], 1, P4, 4), "| 3 elsewhere:", broken([1 if any(s & K == s for s in P4) else 3 for K in range(16)], 1, P4, 4))
    rows = [[1, 1, 0, 0, 1], [0, 1, 1, 0, 1], [0, 0, 1, 1, 1]]; print("   readings q+x1+x2, q+x2+x3, q+x3+x4: prices", {format(K, "04b")[::-1]: x for K, x in enumerate(prices(rows, 4, 5))})
    print("3 ", c, f"{time.time() - t:.0f} s")
