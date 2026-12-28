"""exist_pay.py SEED: a connection existing, found and paying (EXIST_PAY.md). Exact.
1 Theorem 17 in tiny worlds over F3, cost 1 per reading: every world whose readings answer q is possible (family F); classes = same form
  (matroid up to appearance automorphisms fixing q). Exact game values by minimax: D(F), D(C) per class, D_pi(F) = looks to learn the class.
  Checks: max D(C) <= D(F) <= D_pi + max D(C);  D(F) >= D_pi whenever every certificate fixes the class (control: how often it fails otherwise).
  Also: exact renamed copies of a solved world (shared numbers) against its class: how often copies are strictly cheaper.
2 Theorem 18, cost 1 per entry: the swap adversary on brooms (and the reviewer's gadget A, B): solvers of several kinds; every one must read
  at least p entries; checker controls (a solver that claims a plan it has not read is refused); same solvers without the adversary.
3 The ring: L places on a cycle, signpost readings w_i on {y_i, y_i+1} whose bit [w_i in span(r_i, r_i+1)] points to the live place;
  all places look alike (rotations) but two places cannot be swapped alone. A solver that knows the form: readings and entries used."""
import itertools, random, sys, math
from realize import P

# ---------------- part 1: tiny exhaustive games over F3 ----------------
def rank3(vecs):
    rows = [list(v) for v in vecs]; r = 0
    if not rows: return 0
    for c in range(len(rows[0])):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % 3), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]; iv = 1 if rows[r][c] % 3 == 1 else 2; rows[r] = [x * iv % 3 for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % 3: f = rows[i][c]; rows[i] = [(x - f * y) % 3 for x, y in zip(rows[i], rows[r])]
        r += 1
    return r

def tiny(rng):
    while True:
        N = rng.choice([2, 3]); n = rng.choice([3, 4, 5, 6])
        sups = [tuple(sorted(rng.sample(range(N), rng.choice([1, 2])))) for _ in range(n)]
        if sum(len(s) for s in sups) > 10: continue
        qs = tuple(sorted(rng.sample(range(N), rng.choice([1, 2])))); q = [0] * N
        for u in qs: q[u] = rng.choice([1, 2])
        worlds = []
        for ws in itertools.product(*[list(itertools.product([1, 2], repeat=len(s))) for s in sups]):
            R = []
            for s, w in zip(sups, ws):
                v = [0] * N
                for u, x in zip(s, w): v[u] = x
                R.append(tuple(v))
            if rank3(R) == rank3(R + [q]): worlds.append(tuple(R))
        if len(worlds) >= 4: return N, n, sups, q, worlds

def automorphisms(N, n, sups, q):
    G = []
    for pu in itertools.permutations(range(N)):
        if any(q[pu[u]] != q[u] for u in range(N)): continue
        img = [tuple(sorted(pu[u] for u in s)) for s in sups]
        for pr in itertools.permutations(range(n)):
            if all(sups[pr[i]] == img[i] for i in range(n)): G.append((pu, pr))
    return G

def part1(rng, count):
    c = dict(worlds=0, F_sizes=0, classes=0, upper_ok=0, trivial_ok=0, fixes_class=0, left_ok=0, left_fails_without=0,
             copy_classes=0, copy_strictly_cheaper=0, max_save=0, save_eq_Dpi=0, save_pos=0, DF_max=0, Dpi_max=0, control_DF_le_Dpi_fails=0)
    while c["worlds"] < count:
        N, n, sups, q, F = tiny(rng); G = automorphisms(N, n, sups, q); idx = {w: k for k, w in enumerate(F)}
        def matroid(R):
            return tuple(rank3([R[i] for i in range(n) if m >> i & 1] + ([q] if m >> n & 1 else [])) for m in range(1 << (n + 1)))
        def relabel(t, pr):
            out = [0] * len(t)
            for m in range(len(t)):
                mm = (m >> n & 1) << n
                for i in range(n):
                    if m >> i & 1: mm |= 1 << pr[i]
                out[mm] = t[m]
            return tuple(out)
        mats = [matroid(R) for R in F]
        cls = [min(relabel(t, pr) for (_, pr) in G) for t in mats]
        cert = [[rank3([R[i] for i in range(n) if I >> i & 1]) == rank3([R[i] for i in range(n) if I >> i & 1] + [q]) for I in range(1 << n)] for R in F]
        def game(cands, stop):
            memo = {}
            def go(I, cs):
                key = (I, cs)
                if key in memo: return memo[key]
                if stop(I, cs): memo[key] = 0; return 0
                best = 99
                for r in range(n):
                    if I >> r & 1: continue
                    g = {}
                    for w in cs: g.setdefault(F[w][r], []).append(w)
                    best = min(best, 1 + max(go(I | 1 << r, tuple(v)) for v in g.values()))
                memo[key] = best; return best
            return go(0, tuple(cands))
        stop_cert = lambda I, cs: cert[cs[0]][I]
        stop_cls = lambda I, cs: len({cls[w] for w in cs}) == 1
        DF = game(range(len(F)), stop_cert); Dpi = game(range(len(F)), stop_cls)
        byc = {}
        for k, t in enumerate(cls): byc.setdefault(t, []).append(k)
        DC = {t: game(v, stop_cert) for t, v in byc.items()}; mx = max(DC.values())
        fixes = True
        for I in range(1 << n):
            grp = {}
            for k, R in enumerate(F): grp.setdefault(tuple(R[i] for i in range(n) if I >> i & 1), []).append(k)
            for v in grp.values():
                if cert[v[0]][I] and len({cls[k] for k in v}) > 1: fixes = False
        c["worlds"] += 1; c["F_sizes"] += len(F); c["classes"] += len(byc)
        c["upper_ok"] += DF <= Dpi + mx; c["trivial_ok"] += DF >= mx; c["control_DF_le_Dpi_fails"] += DF > Dpi
        c["DF_max"] = max(c["DF_max"], DF); c["Dpi_max"] = max(c["Dpi_max"], Dpi)
        if fixes: c["fixes_class"] += 1; c["left_ok"] += DF >= Dpi
        else: c["left_fails_without"] += DF < Dpi
        for t, v in byc.items():
            s = DF - DC[t]; c["max_save"] = max(c["max_save"], s); c["save_pos"] += s > 0
            if fixes and s > 0: c["save_eq_Dpi"] += s == Dpi
            R1 = F[v[0]]; copies = set()
            for pu, pr in G:
                R2 = [None] * n
                for i in range(n):
                    w = [0] * N
                    for u in range(N): w[pu[u]] = R1[i][u]
                    R2[pr[i]] = tuple(w)
                if tuple(R2) in idx: copies.add(idx[tuple(R2)])
            c["copy_classes"] += 1; c["copy_strictly_cheaper"] += game(sorted(copies), stop_cert) < DC[t]
    print("1 ", c, flush=True)

# ---------------- part 2: entry cost, the swap adversary ----------------
def rnd(r): return r.randrange(1, P)
def broom(r, L, live, gadget):
    W = {}
    for i in range(L):
        a = {('x',): rnd(r), ('y', i): rnd(r)}; W[('r', i)] = a
        if i != live: m = rnd(r); W[('s', i)] = {u: v * m % P for u, v in a.items()}
        else:
            while True:
                b = {('x',): rnd(r), ('y', i): rnd(r)}
                if (a[('x',)] * b[('y', i)] - a[('y', i)] * b[('x',)]) % P: break
            W[('s', i)] = b
    if gadget:
        A = {('y', i): rnd(r) for i in range(L)}; A[('g',)] = rnd(r); lam = rnd(r)
        B = {u: v * lam % P for u, v in A.items()}; B[('y', live)] = (B[('y', live)] + rnd(r)) % P; W[('A',)] = A; W[('B',)] = B
    return W
def live_pair(W, k):
    a, b = W[('r', k)], W[('s', k)]; return (a[('x',)] * b[('y', k)] - a[('y', k)] * b[('x',)]) % P != 0
class Adv:
    def __init__(s, W, live, cands, swap=True): s.W, s.live, s.cands, s.swap = W, live, set(cands), swap; s.touched = set(); s.ans = {}; s.n = 0; s.swaps = 0; s.bad = 0
    def places(s, rd, us):
        pl = set()
        if rd[0] in 'rs': pl.add(rd[1])
        pl |= {u[1] for u in us if u[0] == 'y'}; return pl
    def do_swap(s, a, b):
        mp = {('r', a): ('r', b), ('r', b): ('r', a), ('s', a): ('s', b), ('s', b): ('s', a)}; mu = {('y', a): ('y', b), ('y', b): ('y', a)}
        s.W = {mp.get(k, k): {mu.get(u, u): v for u, v in row.items()} for k, row in s.W.items()}
        s.bad += sum(s.W[k][u] != v for (k, u), v in s.ans.items())
    def read(s, rd, us):
        """read the entries us of reading rd (one entry, or the whole reading); returns their values"""
        pl = s.places(rd, us)
        if s.swap and s.live in pl:
            free = sorted(j for j in s.cands if j not in s.touched and j not in pl)
            if free: j = free[0]; s.do_swap(s.live, j); s.live = j; s.swaps += 1
        s.touched |= pl; s.n += len(us)
        for u in us: s.ans[(rd, u)] = s.W[rd][u]
        return [s.W[rd][u] for u in us]
    def check(s, k):
        """a claimed plan is accepted only if all four entries of the pair were read and it answers x0 in the final world"""
        need = [(('r', k), ('x',)), (('r', k), ('y', k)), (('s', k), ('x',)), (('s', k), ('y', k))]
        return all(e in s.ans for e in need) and live_pair(s.W, k)
def place_by_place(ad, order):
    for i in order:
        for rd in (('r', i), ('s', i)):
            for u in (('x',), ('y', i)): ad.read(rd, [u])
        if live_pair(ad.W, i): return i
def decoder(ad, order, whole=False):
    if whole: A = dict(zip([('g',)] + [('y', i) for i in order], ad.read(('A',), [('g',)] + [('y', i) for i in order])))
    else: A = {('g',): ad.read(('A',), [('g',)])[0]}
    Bg = ad.read(('B',), [('g',)])[0] if not whole else None
    if whole: B = dict(zip([('g',)] + [('y', i) for i in order], ad.read(('B',), [('g',)] + [('y', i) for i in order]))); Bg = B[('g',)]
    lam = Bg * pow(A[('g',)], P - 2, P) % P
    for i in order:
        if whole: a, b = A[('y', i)], B[('y', i)]
        else: a = ad.read(('A',), [('y', i)])[0]; b = ad.read(('B',), [('y', i)])[0]
        if (b - lam * a) % P:
            if whole: ad.read(('r', i), [('x',), ('y', i)]); ad.read(('s', i), [('x',), ('y', i)])
            else:
                for rd in (('r', i), ('s', i)):
                    for u in (('x',), ('y', i)): ad.read(rd, [u])
            return i
def part2(r):
    c = dict(runs=0, below_p=0, refused_honest=0, swap_inconsistent=0)
    rows = []
    for L in (4, 8, 16, 32):
        for kind in ("broom, place by place", "gadget, decoder", "gadget, place by place", "broom, twin: 4 candidates"):
            worst = 0; mean_free = 0
            for t in range(30):
                gad = kind.startswith("gadget"); live = r.randrange(L); W = broom(r, L, live, gad)
                cands = list(range(L)) if "candidates" not in kind else [live] + r.sample([j for j in range(L) if j != live], min(3, L - 1))
                order = r.sample(cands, len(cands))
                for swap in (True, False):
                    ad = Adv({k: dict(v) for k, v in W.items()}, live, cands, swap)
                    k = decoder(ad, order) if "decoder" in kind else place_by_place(ad, order)
                    ok = k is not None and ad.check(k); c["runs"] += 1; c["refused_honest"] += not ok; c["swap_inconsistent"] += ad.bad
                    if swap: worst = max(worst, ad.n); c["below_p"] += ad.n < len(cands)
                    else: mean_free += ad.n / 30
            rows.append((L, kind, len(cands), worst, round(mean_free, 1)))
    print("2  L | solver | p | worst entries against the adversary | mean entries, live place by lot, no adversary")
    for row in rows: print("  ", row)
    # whole readings at cost 1: the gadget decoder against the same adversary
    for L in (8, 32):
        live = r.randrange(L); W = broom(r, L, live, True); ad = Adv(W, live, range(L)); k = decoder(ad, list(range(L)), whole=True)
        print("2  whole readings, gadget, L =", L, ": readings", 4, "entries", ad.n, "accepted", ad.check(k), "swaps", ad.swaps)
    # checker controls: claiming without reading is refused
    L = 8; live = r.randrange(L); W = broom(r, L, live, True); ad = Adv(W, live, range(L), swap=False)
    decoder(ad, [j for j in range(L)], whole=True)
    ad2 = Adv(broom(r, L, live, True), live, range(L), swap=False); ad2.read(('A',), [('g',)] + [('y', i) for i in range(L)]); ad2.read(('B',), [('g',)] + [('y', i) for i in range(L)])
    print("2  controls: plan claimed after reading only A and B accepted:", ad2.check(live), "| the true pair, read, accepted:", ad.check(live))
    print("2 ", c, flush=True)

# ---------------- part 3: the ring with signposts ----------------
def ring(r, L, live, orient, swapped):
    h = L // 2; W = {}
    for i in range(L):
        a = {('x',): rnd(r), ('y', i): rnd(r)}; W[('r', i)] = a
        if i != live: m = rnd(r); W[('s', i)] = {u: v * m % P for u, v in a.items()}
        else:
            while True:
                b = {('x',): rnd(r), ('y', i): rnd(r)}
                if (a[('x',)] * b[('y', i)] - a[('y', i)] * b[('x',)]) % P: break
            W[('s', i)] = b
    bits = []
    for i in range(L):
        j = (i + 1) % L; d = (live - i) % L if orient > 0 else (i - live) % L
        bit = (1 <= d <= h) if orient > 0 else (0 <= d <= h - 1)
        ai, bi, aj, bj = W[('r', i)][('x',)], W[('r', i)][('y', i)], W[('r', j)][('x',)], W[('r', j)][('y', j)]
        cc = rnd(r); dd = (-cc * ai % P) * bj % P * pow(aj * bi % P, P - 2, P) % P
        if not bit:
            while True:
                e = rnd(r)
                if e != dd: dd = e; break
        W[('w', i)] = {('y', i): cc, ('y', j): dd}; bits.append(bit)
    if swapped: W[('r', live)], W[('s', live)] = W[('s', live)], W[('r', live)]
    return W, bits
def in_span2(u, v, w, keys):
    """is w in the span of u, v (vectors given as dicts on keys)? rank of 3 vectors on <= 3 coordinates, mod P"""
    M = [[x.get(k, 0) for k in keys] for x in (u, v, w)]
    det = lambda m: (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])) % P
    if len(keys) == 3: return det(M) == 0
    return True
def ring_solver(W, L):
    h = L // 2; read = set()
    def get(k): read.add(k); return W[k]
    def bit(i):
        j = (i + 1) % L; return in_span2(get(('r', i)), get(('r', j)), get(('w', i)), [('x',), ('y', i), ('y', j)])
    seen = {}
    for pos in [0, h, h // 2, h + h // 2, h // 4, h + h // 4, 3 * h // 4, h + 3 * h // 4]:
        seen[pos] = bit(pos)
        if True in seen.values() and False in seen.values(): break
    i1 = next(p for p, b in seen.items() if b); i0 = min((p for p, b in seen.items() if not b), key=lambda p: (p - i1) % L)
    while (i0 - i1) % L > 1:
        mid = (i1 + (i0 - i1) % L // 2) % L
        if bit(mid): i1 = mid
        else: i0 = mid
    b = (i1 + 1) % L
    for k in [b, (b + 1) % L, (b - 1) % L, (b + h) % L] + list(range(L)):
        get(('r', k)); get(('s', k))
        if live_pair(W, k): return k, read
def part3(r):
    c = dict(worlds=0, found=0, fallback=0, bits_as_built=0)
    print("3  L | worst readings | worst entries | 3 log2 L + 6 | fresh (2L readings, 4L entries) | floor p = L entries if places could be swapped")
    for L in (8, 16, 32, 64, 128, 256):
        wr = we = 0
        for live in (range(L) if L <= 64 else r.sample(range(L), 24)):
            for orient in (1, -1):
                for sw in (0, 1):
                    W, bits = ring(r, L, live, orient, sw); k, read = ring_solver(W, L); c["worlds"] += 1; c["found"] += k == live
                    if not sw: c["bits_as_built"] += all(in_span2(W[('r', i)], W[('r', (i + 1) % L)], W[('w', i)], [('x',), ('y', i), ('y', (i + 1) % L)]) == bits[i] for i in range(L))
                    wr = max(wr, len(read)); we = max(we, sum(len(W[k2]) for k2 in read))
        print("  ", L, wr, we, round(3 * math.log2(L) + 6, 1), (2 * L, 4 * L), L)
    # the only pair answering x0 is the live pair; plans of three readings exist (signposts with r's), none of two elsewhere
    L = 8; W, bits = ring(r, L, 3, 1, 0); names = list(W)
    def answers(S):
        keys = sorted({u for k in S for u in W[k]} | {('x',)}); M = [[W[k].get(u, 0) for u in keys] for k in S]
        from realize import rank_basis
        return len(rank_basis(M)) == len(rank_basis(M + [[1 if u == ('x',) else 0 for u in keys]]))
    pairs = [S for S in itertools.combinations(names, 2) if answers(S)]
    triples = sum(1 for S in itertools.combinations(names, 3) if answers(S))
    print("3  L = 8: pairs answering x0:", pairs, "| triples answering x0:", triples)
    print("3 ", c, flush=True)

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1; r = random.Random(seed)
    part1(r, 150); part2(r); part3(r)
