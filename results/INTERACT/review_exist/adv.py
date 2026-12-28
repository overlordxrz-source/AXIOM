"""Reviewer's own exchange adversary and cleverer solvers (per entry), and the ring searched exhaustively.
Usage: adv.py SEED"""
import random, sys, itertools, math
P = 2 ** 31 - 1
def rnd(r): return r.randrange(1, P)
inv = lambda a: pow(a, P - 2, P)

def gadget(r, L, live):
    W = {}
    for i in range(L):
        a = (rnd(r), rnd(r))
        if i == live:
            while True:
                b = (rnd(r), rnd(r))
                if (a[0] * b[1] - a[1] * b[0]) % P: break
        else:
            m = rnd(r); b = (a[0] * m % P, a[1] * m % P)
        for nm, v in (('r', a), ('s', b)):
            W[((nm, i), 'x')] = v[0]; W[((nm, i), ('y', i))] = v[1]
    lam = rnd(r)
    for i in range(L):
        A = rnd(r); W[(('A',), ('y', i))] = A; W[(('B',), ('y', i))] = (lam * A + (rnd(r) if i == live else 0)) % P
    Ag = rnd(r); W[(('A',), 'g')] = Ag; W[(('B',), 'g')] = lam * Ag % P
    return W

def place_of(e):
    (R, u) = e
    if R[0] in 'rs': return R[1]
    if isinstance(u, tuple) and u[0] == 'y': return u[1]
    return None

class Exchange:
    """answers entries; when an entry touches the live place and another place is untouched, exchange the two places"""
    def __init__(s, W, live, L, on=True):
        s.W, s.live, s.L, s.on = dict(W), live, L, on; s.touched = set(); s.ans = {}; s.changed = 0; s.n = 0
    def sigma(s, a, b):
        def mp(x):
            if isinstance(x, tuple) and len(x) == 2 and x[0] in ('r', 's', 'y') and x[1] in (a, b): return (x[0], b if x[1] == a else a)
            return x
        s.W = {(mp(R), mp(u)): v for (R, u), v in s.W.items()}
        s.changed += sum(s.W[e] != v for e, v in s.ans.items())
    def read(s, e):
        pl = place_of(e)
        if s.on and pl == s.live:
            free = [j for j in range(s.L) if j not in s.touched and j != pl]
            if free: j = free[0]; s.sigma(s.live, j); s.live = j
        if pl is not None: s.touched.add(pl)
        s.n += 1; s.ans[e] = s.W[e]; return s.W[e]
    def pair_ok(s, k):
        es = [((nm, k), u) for nm in 'rs' for u in ('x', ('y', k))]
        if not all(e in s.ans for e in es): return False
        a = (s.W[es[0]], s.W[es[1]]); b = (s.W[es[2]], s.W[es[3]]); return (a[0] * b[1] - a[1] * b[0]) % P != 0

def ratio_solver(ad, L, order):
    """knows the gadget's form; never reads g: compares ratios B/A at the y's; the odd one out (or the last by elimination) is live"""
    rat = {}
    for i in order:
        if len(rat) == L - 1:
            vals = list(rat.values())
            if len(set(vals)) == 1: k = [j for j in order if j not in rat][0]; break
        rat[i] = ad.read((('B',), ('y', i))) * inv(ad.read((('A',), ('y', i)))) % P
        vals = list(rat.values()); cnt = {v: vals.count(v) for v in vals}
        if len(cnt) == 2 and max(cnt.values()) >= 2:
            odd = [v for v in cnt if cnt[v] == 1][0]; k = [j for j in rat if rat[j] == odd][0]; break
    else:
        k = [j for j in order if j not in rat][0] if len(rat) < L else None
    for nm in 'rs':
        for u in ('x', ('y', k)): ad.read(((nm, k), u))
    return k

def copy_solver(ad, L, twin_x, twin_live, order):
    """holds an exact renamed copy: one entry per place identifies the twin's place; the last place by elimination"""
    dead = 0
    for i in order:
        if dead == L - 1: k = i; break
        v = ad.read((('r', i), 'x'))
        if twin_x[v] == twin_live: k = i; break
        dead += 1
    for nm in 'rs':
        for u in ('x', ('y', k)):
            if ((nm, k), u) not in ad.ans: ad.read(((nm, k), u))
    return k

def part_adv(r):
    out = []
    for L in (3, 4, 8, 16, 32, 64):
        for kind in ('ratio', 'copy'):
            worst_adv = worst_all = 0; below = changed = bad = 0; runs = 0
            for live in range(L):
                for rep in range(3):
                    W = gadget(r, L, live)
                    twin_x, twin_live = None, None
                    if kind == 'copy':
                        # the twin is the world itself before renaming; the target is a renamed copy (places permuted, r/s swapped)
                        perm = list(range(L)); r.shuffle(perm); flips = [r.randrange(2) for _ in range(L)]
                        T = W; twin_live = live; twin_x = {}
                        for i in range(L):
                            twin_x[T[(('r', i), 'x')]] = i; twin_x[T[(('s', i), 'x')]] = i
                        W2 = {}
                        for (R, u), v in T.items():
                            if R[0] in 'rs':
                                i = R[1]; j = perm[i]; nm = R[0] if not flips[i] else ('s' if R[0] == 'r' else 'r')
                                W2[((nm, j), u if u == 'x' else ('y', j))] = v
                            elif isinstance(u, tuple): W2[(R, ('y', perm[u[1]]))] = v
                            else: W2[(R, u)] = v
                        W = W2; live_t = perm[live]
                    else: live_t = live
                    for on in (True, False):
                        ad = Exchange(W, live_t, L, on); order = list(range(L)) if on else r.sample(range(L), L)
                        k = ratio_solver(ad, L, order) if kind == 'ratio' else copy_solver(ad, L, twin_x, twin_live, order)
                        ok = ad.pair_ok(k); bad += not ok; runs += 1; changed += ad.changed
                        if on: worst_adv = max(worst_adv, ad.n); below += ad.n < L
                        else: worst_all = max(worst_all, ad.n)
            out.append((L, kind, worst_adv, worst_all, below, changed, bad, runs))
    print("D  L | solver | worst vs exchange adversary | worst over all live places (no adversary) | runs below p | earlier answers changed | plans refused | runs")
    for o in out: print("  ", o)
    # control: a solver that claims the pair after reading only A and B must be refused; a solver that skips one entry too
    W = gadget(r, 8, 3); ad = Exchange(W, 3, 8, False)
    for i in range(8): ad.read((('A',), ('y', i))); ad.read((('B',), ('y', i)))
    ad2 = Exchange(W, 3, 8, False)
    for nm, u in (('r', 'x'), ('r', ('y', 3)), ('s', 'x')): ad2.read(((nm, 3), u))
    print("D  controls: claim after A, B only accepted:", ad.pair_ok(3), "| claim with 3 of 4 entries accepted:", ad2.pair_ok(3))

# ---------------- the ring ----------------
def ring(r, L, live, orient, swapped):
    h = L // 2; W = {}
    for i in range(L):
        a = (rnd(r), rnd(r))
        if i == live:
            while True:
                b = (rnd(r), rnd(r))
                if (a[0] * b[1] - a[1] * b[0]) % P: break
        else: m = rnd(r); b = (a[0] * m % P, a[1] * m % P)
        W[('r', i)] = {'x': a[0], ('y', i): a[1]}; W[('s', i)] = {'x': b[0], ('y', i): b[1]}
    for i in range(L):
        j = (i + 1) % L
        bit = (1 <= (live - i) % L <= h) if orient > 0 else (0 <= (i - live) % L <= h - 1)
        ai, bi = W[('r', i)]['x'], W[('r', i)][('y', i)]; aj, bj = W[('r', j)]['x'], W[('r', j)][('y', j)]
        c = rnd(r); d = (-c * ai % P) * bj % P * inv(aj * bi % P) % P
        if not bit: d = (d + rnd(r)) % P or 1
        W[('w', i)] = {('y', i): c, ('y', j): d}
    if swapped: W[('r', live)], W[('s', live)] = W[('s', live)], W[('r', live)]
    return W

def rank(rows):
    rows = [list(x) for x in rows]; rk = 0
    for c in range(len(rows[0]) if rows else 0):
        pv = next((i for i in range(rk, len(rows)) if rows[i][c] % P), None)
        if pv is None: continue
        rows[rk], rows[pv] = rows[pv], rows[rk]; iv = inv(rows[rk][c]); rows[rk] = [x * iv % P for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]: f = rows[i][c]; rows[i] = [(x - f * y) % P for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def answers(W, S):
    keys = sorted({u for k in S for u in W[k]} | {'x'}, key=str)
    M = [[W[k].get(u, 0) for u in keys] for k in S]; q = [1 if u == 'x' else 0 for u in keys]
    return rank(M) == rank(M + [q])

def note_solver(W, L):
    """the note's strategy, rewritten: two opposite signposts, halve to a 1->0 edge, check b, b+1, b-1, b+h"""
    h = L // 2; read = set()
    def get(k): read.add(k); return W[k]
    def bit(i):
        j = (i + 1) % L; R = [get(('r', i)), get(('r', j)), get(('w', i))]; keys = ['x', ('y', i), ('y', j)]
        return rank([[x.get(u, 0) for u in keys] for x in R]) < 3
    seen = {}
    for pos in [0, h, h // 2, h + h // 2]:
        seen[pos] = bit(pos)
        if len(set(seen.values())) == 2: break
    i1 = next(p for p, b in seen.items() if b); i0 = min((p for p, b in seen.items() if not b), key=lambda p: (p - i1) % L)
    while (i0 - i1) % L > 1:
        mid = (i1 + (i0 - i1) % L // 2) % L
        if bit(mid): i1 = mid
        else: i0 = mid
    b = (i1 + 1) % L
    for k in [b, (b + 1) % L, (b - 1) % L, (b + h) % L] + list(range(L)):
        get(('r', k)); get(('s', k))
        a, c = W[('r', k)], W[('s', k)]
        if (a['x'] * c[('y', k)] - a[('y', k)] * c['x']) % P: return k, read

def part_ring(r):
    print("R  L | worst readings over ALL live places, both orientations, both labellings | worst entries | worlds | found")
    for L in (8, 16, 32, 64, 128, 256):
        wr = we = 0; n = found = 0
        for live in range(L):
            for orient in (1, -1):
                for sw in (0, 1):
                    W = ring(r, L, live, orient, sw); k, read = note_solver(W, L); n += 1; found += k == live
                    wr = max(wr, len(read)); we = max(we, sum(len(W[x]) for x in read))
        print("  ", L, wr, we, n, found)
    # structure at L = 8: pairs and triples answering x0; triples avoiding the live place (so (L) fails for 'a plan')
    for orient in (1, -1):
        W = ring(r, 8, 3, orient, 0); names = list(W)
        pairs = [S for S in itertools.combinations(names, 2) if answers(W, S)]
        tri = [S for S in itertools.combinations(names, 3) if answers(W, S)]
        avoid = [S for S in tri if not any(k[0] in 'rs' and k[1] == 3 for k in S)]
        bits_ok = all((rank([[W[x].get(u, 0) for u in ['x', ('y', i), ('y', (i + 1) % 8)]] for x in (('r', i), ('r', (i + 1) % 8), ('w', i))]) < 3)
                      == ((1 <= (3 - i) % 8 <= 4) if orient > 0 else (0 <= (i - 3) % 8 <= 3)) for i in range(8))
        print(f"R  L=8 orient {orient}: pairs answering x0 {pairs} | triples {len(tri)} | triples with no reading of the live place {len(avoid)} | bits as built {bits_ok}")

if __name__ == '__main__':
    r = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    part_adv(r); part_ring(r)
