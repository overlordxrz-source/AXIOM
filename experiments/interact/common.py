"""common.py N M W WORLDS SEED    how common are the effects when nothing is built for them?   (exact, modulo a large prime)
World by lot: N unknown numbers, M readings, each a random mixture of W unknowns; questions: three single unknowns (those with an answer). All sets of readings are tried.
Counted: does the true cost table obey the rules; how often two or three questions cost less together; how often finishing one first (by its best cheapest plan, best order) is dearer than planning together; how often three save although no two of them do."""
import itertools, random, sys
from realize import P, rules, rank_basis
def fast(rows, k, N):
    """bit set of questions answered by every set of readings (depth first, reduced basis carried along)"""
    M = len(rows); out = {}
    def add(B, r):
        r = list(r)
        for p, b in B.items():
            if r[p]: c = r[p]; r = [(x - c * y) % P for x, y in zip(r, b)]
        p = next((i for i, x in enumerate(r) if x), None)
        if p is None: return None
        v = pow(r[p], P - 2, P); r = [x * v % P for x in r]; C = {q: [(x - b[p] * y) % P for x, y in zip(b, r)] if b[p] else b for q, b in B.items()}; C[p] = r; return C
    def go(i, B, S):
        a = sum(1 << q for q in range(k) if q in B and not any(B[q][:q]) and not any(B[q][q + 1:])); out[S] = a
        for j in range(i, M):
            C = add(B, rows[j])
            if C is not None: go(j + 1, C, S | 1 << j)
    go(0, {}, 0); return out
def look(N, M, W, r):
    k = 3; rows = [[0] * N for _ in range(M)]
    for x in rows:
        for c in r.sample(range(N), W): x[c] = r.randrange(1, P)
    out = fast(rows, k, N); n = lambda x: bin(x).count("1"); f = [0] + [99] * 7
    for S, a in out.items():
        for b in range(1, 8):
            if a & b == b and n(S) < f[b]: f[b] = n(S)
    if 99 in f: return None
    seq = {}                                      # finish i by a cheapest plan of its own, then add as little as possible for j
    for i, j in itertools.permutations(range(k), 2):
        one = [S for S, a in out.items() if a >> i & 1 and n(S) == f[1 << i]]; both = [S for S, a in out.items() if a >> i & 1 and a >> j & 1]; e = [min(n(T & ~S) for T in both) for S in one]; seq[i, j] = (f[1 << i] + min(e), f[1 << i] + max(e))
    return f, seq
if __name__ == "__main__":
    N, M, W, T, seed = map(int, sys.argv[1:]); r = random.Random(seed); c = dict(worlds=0, broken_rule=0, pairs=0, pair_saves=0, together_beats_best_order=0, together_beats_unlucky_plan=0, no_pair_saves=0, yet_three_save=0); s = [0, 0]
    while c["worlds"] < T:
        x = look(N, M, W, r)
        if x is None: continue
        f, q = x; c["worlds"] += 1; c["broken_rule"] += not rules(f, 3); sv = 0
        for i, j in ((0, 1), (0, 2), (1, 2)):
            a = 1 << i | 1 << j; c["pairs"] += 1; g = f[a] < f[1 << i] + f[1 << j]; sv += g; c["pair_saves"] += g; c["together_beats_best_order"] += f[a] < min(q[i, j][0], q[j, i][0]); c["together_beats_unlucky_plan"] += f[a] < max(q[i, j][1], q[j, i][1]); s[0] += f[a]; s[1] += f[1 << i] + f[1 << j]
        if not sv: c["no_pair_saves"] += 1; c["yet_three_save"] += f[7] < f[1] + f[2] + f[4]
    print(f"{N} unknowns, {M} readings of {W}:", c, f"| pairs cost {s[0] / s[1]:.3f} of their separate bills")
