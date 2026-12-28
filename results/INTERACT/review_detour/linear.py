"""Reviewer's own linear-world checks (independent of detour.py).
Determinacy by kernels: after reading S, the consistent changes are {d : L d = 0, d_S = 0}; a linear question Q is
settled iff Q . d = 0 on that kernel (Theorem 29; adaptivity cannot help, so set costs are tree costs).
Kernel of L restricted to the unread columns U, by exact Fraction elimination."""
import itertools, random, sys, time
from fractions import Fraction as Fr
INF = 10**6

def kernel(L, U):
    M = [[Fr(row[j]) for j in U] for row in L]; piv = []; r = 0; m = len(U)
    for c in range(m):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; inv = 1 / M[r][c]; M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    basis = []
    for c in range(m):
        if c in piv: continue
        v = [Fr(0)] * m; v[c] = Fr(1)
        for i, pc in enumerate(piv): v[pc] = -M[i][c]
        basis.append(v)
    return basis

class Lin:
    def __init__(self, L, Qs, n):
        self.L, self.Qs, self.n = L, Qs, n; self.cache = {}
    def settled(self, S):            # S bitmask -> tuple of bools, one per question
        if S in self.cache: return self.cache[S]
        U = [j for j in range(self.n) if not (S >> j) & 1]
        K = kernel(self.L, U) if U else []
        res = tuple(all(sum(Fr(Q[j]) * v[t] for t, j in enumerate(U)) == 0 for v in K) for Q in self.Qs)
        self.cache[S] = res; return res
    def all_masks(self):
        return sorted(range(1 << self.n), key=lambda s: bin(s).count('1'))
    def pair(self, i=0, j=1):
        A = B = C = INF; setsF = []; both = []
        for S in self.all_masks():
            st = self.settled(S); k = bin(S).count('1')
            if st[i]: A = min(A, k)
            if st[j]: B = min(B, k)
            if st[i] and st[j]: C = min(C, k); both.append(S)
        def E(q, own):
            best = INF
            for S in self.all_masks():
                if bin(S).count('1') != own or not self.settled(S)[q]: continue
                for T in both:
                    if T & S == S: best = min(best, bin(T).count('1')); break   # both is sorted by size
            return best
        return A, B, C, E(i, A), E(j, B)

def sums(a, b, J, wz=None):
    n = a + b + J; wz = wz or [i + 1 for i in range(J)]
    L = [[1] * a + [0] * b + [-1] * J, [0] * a + [1] * b + [-w for w in wz]]
    return Lin(L, [[1] * a + [0] * (b + J), [0] * a + [1] * b + [0] * J], n)

def greedy_runs(W, k):
    """every order and every choice among smallest extensions; returns list of (list of (q, paid))"""
    runs = []
    def go(R, left, paid):
        if not left: runs.append(paid); return
        for q in left:
            rest = [j for j in range(W.n) if not (R >> j) & 1]; found = None
            for size in range(len(rest) + 1):
                ext = [T for T in itertools.combinations(rest, size) if W.settled(R | sum(1 << t for t in T))[q]]
                if ext: found = (size, ext); break
            size, ext = found
            for T in ext: go(R | sum(1 << t for t in T), [x for x in left if x != q], paid + [(q, size)])
    go(0, list(range(k)), []); return runs

def rank_mod(L, rows):
    def rk(M):
        M = [[Fr(x) for x in r] for r in M]; r = 0
        for c in range(len(M[0]) if M else 0):
            p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
            if p is None: continue
            M[r], M[p] = M[p], M[r]
            for i in range(len(M)):
                if i != r and M[i][c] != 0:
                    f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
            r += 1
        return r
    return rk(L + rows) - rk(L)

def main(part):
    out = []
    def p(*a): s = ' '.join(map(str, a)); print(s, flush=True); out.append(s)
    t0 = time.time()
    if part == 'astra':
        for r in (2, 3):
            for J in range(r, 2 * r + 1):
                A, B, C, EF, EG = sums(r, r, J).pair()
                want = (r, r, J, 2 * r if J > r else r, 2 * r if J > r else r)
                p(f"sums r={r} J={J}: A B C E_F E_G = {(A, B, C, EF, EG)}  table {want}  {'same' if (A, B, C, EF, EG) == want else 'DIFFERENT'}")
        A, B, C, EF, EG = sums(4, 4, 5).pair(); p(f"sums r=4 J=5: {(A, B, C, EF, EG)} (table (4,4,5,8,8))")
        # control: equal weights -> the two questions coincide modulo the promise
        A, B, C, EF, EG = sums(2, 2, 3, wz=[1, 1, 1]).pair(); p(f"control equal z-weights r=2 J=3: {(A, B, C, EF, EG)} (expect C=2, no penalty)")
    if part == 'unequal':
        for a, b, J in [(2, 3, 3), (2, 4, 4), (3, 2, 4), (3, 4, 4), (4, 3, 5), (2, 5, 5), (3, 5, 5), (4, 2, 5)]:
            A, B, C, EF, EG = sums(a, b, J).pair()
            pred = (a - 1) if (a < b and J == b) else ((b - 1) if (a >= b and J == a + 1) else None)
            p(f"sums a={a} b={b} J={J}: A B C = {(A, B, C)} P_F = {EF - C} (formula {pred}) P_G = {EG - C}; min(A,B)-1 = {min(A, B) - 1}")
    if part == 'random30b':
        rng = random.Random(11); tried = pos = bad_b = bad_min = 0; hist = {}
        for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 150):
            a, b = rng.randint(1, 3), rng.randint(1, 3); J = rng.randint(2, 4); n = a + b + J
            wp = [rng.randint(1, 3) for _ in range(a)]; wq = [rng.randint(1, 3) for _ in range(b)]
            u = [rng.randint(-2, 3) for _ in range(J)]; v = [rng.randint(-2, 3) for _ in range(J)]
            L = [wp + [0] * b + [-x for x in u], [0] * a + wq + [-x for x in v]]
            if rng.random() < 0.3: L.append([rng.randint(-1, 1) for _ in range(n)])
            F = [rng.randint(0, 2) for _ in range(a)] + [0] * b + [rng.choice([0, 0, 1]) for _ in range(J)]
            G = [0] * a + [rng.randint(0, 2) for _ in range(b)] + [rng.choice([0, 0, 1]) for _ in range(J)]
            W = Lin(L, [F, G], n); A, B, C, EF, EG = W.pair()
            if min(A, B) == 0 or INF in (A, B): continue
            tried += 1
            for P_, own, oth in ((EF - C, A, B), (EG - C, B, A)):
                hist[P_] = hist.get(P_, 0) + 1; pos += P_ > 0
                bad_b += P_ > own - 1; bad_min += P_ > min(own, oth) - 1
        p(f"random sums-like linear worlds {tried}: penalties {dict(sorted(hist.items()))}; above A-1: {bad_b}; above min(A,B)-1: {bad_min}")
    if part == 'greedy':
        for r, k in ((2, 3), (3, 3), (2, 4)):
            J = r + k - 1; n = k * r + J
            L = [[1 if j // r == i else 0 for j in range(k * r)] + [-(t + 1) ** i for t in range(J)] for i in range(k)]
            Qs = [[1 if j // r == i else 0 for j in range(k * r)] + [0] * J for i in range(k)]
            W = Lin(L, Qs, n)
            C = min(bin(S).count('1') for S in range(1 << n) if all(W.settled(S))) if n <= 14 else None
            runs = greedy_runs(W, k); tots = sorted({sum(c for _, c in run) for run in runs})
            p(f"Vandermonde world k={k} r={r}: C = {C} (r+k-1 = {r + k - 1}), greedy totals over {len(runs)} runs {tots} (k*r = {k * r})")
        rng = random.Random(5); worlds = above = bad = tight = 0
        for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 40):
            k = 3; ln = [rng.randint(1, 2) for _ in range(k)]; J = rng.randint(2, 3); n = sum(ln) + J
            L = []; off = 0
            for i in range(k):
                row = [0] * n
                for j in range(ln[i]): row[off + j] = rng.randint(1, 2)
                off += ln[i]
                for t in range(J): row[sum(ln) + t] = -rng.randint(-1, 3)
                L.append(row)
            Qs = []; off = 0
            for i in range(k):
                q = [0] * n
                for j in range(ln[i]): q[off + j] = L[i][off + j]
                off += ln[i]; Qs.append(q)
            W = Lin(L, Qs, n)
            if any(W.settled(0)): continue
            C = min(bin(S).count('1') for S in range(1 << n) if all(W.settled(S)))
            runs = greedy_runs(W, k); worlds += 1
            for run in runs:
                tot = sum(c for _, c in run); rk = rank_mod(L, [Qs[q] for q, _ in run[:-1]])
                bound = C + sum(c for _, c in run[:-1]) - rk
                above += tot > C; bad += tot > bound; tight += (tot == bound and tot > C)
        p(f"random bundle-like linear worlds, 3 questions: {worlds}; greedy runs above C: {above}; above Theorem 31's bound: {bad}; runs meeting the bound with a loss: {tight}")
    p(f"[{part}] {round(time.time() - t0, 1)} s")
    open(f'/Users/overlord/Projects/AXIOM/scratch/review_detour/linear_{part}.log', 'w').write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main(sys.argv[1])
