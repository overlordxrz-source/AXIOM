"""Reviewer's own check of Theorem 19 with its exceptions, and controls.
rank over GF(Q), Q = 2^61 - 1 (not the author's prime); matching by my own Kuhn search.
Series:
 G1  generic vectors + 1-3 single-unknown vectors (questions/facts) of small arbitrary weights + ONE fixed vector, weights in {1,2}
 C2  same but TWO fixed vectors, weights in {1,2}            (control: should fail sometimes)
 C2r same but two fixed vectors with random weights            (should not fail: random = generic)
 S   every weight in {1,2} ("natural small integers")           (how often the look is wrong)
For every world, every subset X of its vectors: compare rank(X) with nu(X)."""
import random, sys
Q = (1 << 61) - 1
def rank(vs, n):
    rows = [list(v) for v in vs]; r = 0
    for c in range(n):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % Q), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]; inv = pow(rows[r][c], Q - 2, Q)
        rows[r] = [x * inv % Q for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % Q:
                f = rows[i][c]; rows[i] = [(x - f * y) % Q for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
def nu(sups):
    owner = {}
    def try_(i, seen):
        for u in sups[i]:
            if u in seen: continue
            seen.add(u)
            if u not in owner or try_(owner[u], seen): owner[u] = i; return True
        return False
    return sum(try_(i, set()) for i in range(len(sups)))
def mk(rnd, n, S, small=None):
    v = [0] * n
    for u in S: v[u] = rnd.choice(small) if small else rnd.randrange(1, Q)
    return v
def world(rnd, kind):
    n = rnd.randint(4, 6); m = rnd.randint(4, 7)
    small = (1, 2) if kind == "S" else None
    V = [mk(rnd, n, rnd.sample(range(n), rnd.randint(1, 3)), small) for _ in range(m)]
    if kind != "S":
        V += [mk(rnd, n, [rnd.randrange(n)], (1, 2, 3)) for _ in range(rnd.randint(1, 3))]   # unit questions/facts, arbitrary weights, repeats allowed
        nfix = 1 if kind == "G1" else 2
        for _ in range(nfix):
            V.append(mk(rnd, n, rnd.sample(range(n), rnd.randint(2, 3)), None if kind == "C2r" else (1, 2)))
    return n, V
def check(rnd, kind, worlds):
    sets = bad = badworlds = 0; example = None
    for _ in range(worlds):
        n, V = world(rnd, kind); S = [[u for u in range(n) if v[u]] for v in V]; b = 0
        for mask in range(1, 1 << len(V)):
            idx = [i for i in range(len(V)) if mask >> i & 1]
            rk, mt = rank([V[i] for i in idx], n), nu([S[i] for i in idx]); sets += 1
            if rk != mt:
                b += 1
                if example is None or len(idx) < len(example[0]): example = ([V[i] for i in idx], rk, mt)
        bad += b; badworlds += b > 0
    print(kind, f"worlds {worlds}, sets {sets}, sets with rank != nu {bad}, worlds with a difference {badworlds}",
          "| smallest example:" if example else "", example if example else "", flush=True)
if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 7; rnd = random.Random(seed)
    for kind in ("G1", "C2", "C2r", "S"): check(rnd, kind, 120)
