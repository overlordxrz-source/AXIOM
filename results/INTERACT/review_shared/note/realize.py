"""realize.py K CAP      which cost tables can k independent questions have?   (exact, integers modulo a large prime)
World: unknown numbers; a list of allowed readings, each a fixed sum of unknowns with weights, each costs 1. f(A) = fewest readings from which all questions in A follow.
Claim: a table f is possible exactly if  f(0)=0, f(A) <= f(B) for A inside B, f(A) >= |A|, and f(A or B) + |A and B| <= f(A) + f(B).
For every table with values up to CAP that obeys the rules, a world is built (for every set A a bundle of f(A) fresh readings: its questions mixed with f(A)-|A| private unknowns) and its true table is found by trying ALL sets of readings."""
import itertools, random, sys
P = 2 ** 31 - 1
def rank_basis(rows):
    """reduced rows by pivot"""
    B = {}
    for r in rows:
        r = list(r)
        for p, b in B.items():
            if r[p]: c = r[p]; r = [(x - c * y) % P for x, y in zip(r, b)]
        p = next((i for i, x in enumerate(r) if x), None)
        if p is None: continue
        v = pow(r[p], P - 2, P); r = [x * v % P for x in r]
        for q in B:
            if B[q][p]: c = B[q][p]; B[q] = [(x - c * y) % P for x, y in zip(B[q], r)]
        B[p] = r
    return B
def answered(rows, k):
    """bit set of the questions (unknowns 0..k-1) that follow from the readings"""
    B = rank_basis(rows); return sum(1 << i for i in range(k) if i in B and all(x == 0 for j, x in enumerate(B[i]) if j != i))
def table(rows, k, cap):
    """true cost of every set of questions by all sets of readings up to size cap"""
    best = {0: 0}
    for n in range(1, cap + 1):
        for S in itertools.combinations(rows, n):
            a = answered(S, k); s = a
            while s:
                if s not in best: best[s] = n
                s = (s - 1) & a
        if (1 << k) - 1 in best: break
    return best
def rules(f, k):
    A = range(1 << k); n = lambda x: bin(x).count("1")
    return all(f[a] >= n(a) for a in A) and all(f[a] <= f[b] for a in A for b in A if a & b == a) and all(f[a | b] + n(a & b) <= f[a] + f[b] for a in A for b in A)
def world(f, k, rnd):
    """bundles; only sets whose price is not already explained by a bigger or two smaller ones get one"""
    n = lambda x: bin(x).count("1"); need = [a for a in range(1, 1 << k) if not any(f[b] == f[a] for b in range(1 << k) if b != a and b & a == a) and not any(f[b] + f[c] - n(b & c) == f[a] for b in range(1, a) for c in range(1, 1 << k) if b | c == a and b != a and c != a)]
    width = k + sum(f[a] - n(a) for a in need); rows = []; at = k
    for a in need:
        z = f[a] - n(a); cols = [i for i in range(k) if a >> i & 1] + list(range(at, at + z)); at += z
        for _ in range(f[a]): r = [0] * width; [r.__setitem__(c, rnd.randrange(1, P)) for c in cols]; rows.append(r)
    return rows
if __name__ == "__main__":
    k, cap = int(sys.argv[1]), int(sys.argv[2]); full = (1 << k) - 1; rnd = random.Random(1); ok = bad = tot = 0; most = 0
    order = sorted(range(1, 1 << k), key=lambda a: bin(a).count("1"))
    def go(i, f):
        global ok, bad, tot, most
        if i == len(order):
            tot += 1
            if not rules(f, k): return
            R = world(f, k, rnd); most = max(most, len(R)); t = table(R, k, max(f)); good = all(t.get(a) == f[a] for a in range(1 << k)); ok += good; bad += not good
            if not good and bad < 4: print("NOT AS CLAIMED", f, t)
            return
        a = order[i]; lo = max([f[b] for b in range(a) if b & a == b and b != a] + [bin(a).count("1")]); hi = min([cap] + [f[b] + f[c] - bin(b & c).count("1") for b in range(1, a) if b & a == b for c in range(1, a) if b | c == a and c & a == c])
        for v in range(lo, hi + 1): f[a] = v; go(i + 1, f)
        f[a] = 0
    go(0, [0] * (1 << k)); print(f"k = {k}, values up to {cap}: {ok + bad} tables obey the rules, {ok} have a world with exactly that table, {bad} not; most readings in a world {most}")
