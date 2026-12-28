"""methods.py SEED: sharing facts against sharing methods (FACTS_AND_METHODS.md).   exact, modulo a large prime
1 Theorem 13: every price f(A | K) is the same after a change of coordinates (v -> v T, T invertible), though supports change;
  blocks with no common unknown add up; control: one reading joining the blocks breaks it sometimes.
2 Theorem 14, the broom: question x0; places i with readings r_i, s_i on {x0, y_i}, dead (s_i a multiple of r_i) or live; a pendant path of
  length c(i) on y_i gives place i its look. One live place. f(x0) = 2, the only cheapest plans lie at the live place, pendants are in none.
  Adversary: a place shows dead or live only when both its readings are inspected. Inspections until a live pair is certified,
  for several orders: without the twin (all L places possible) and with it (only the p places that look like the twin's live place).
3 Theorem 15: coordinates in which a cheapest plan S becomes unit vectors: S then has single-unknown supports covering q, prices unchanged."""
import itertools, random, sys, time
from realize import P, rank_basis
from shared import price, inspan
sup = lambda v: frozenset(i for i, x in enumerate(v) if x)
def inv(B):
    n = len(B); A = [list(r) + [int(i == j) for j in range(n)] for i, r in enumerate(B)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c]); A[c], A[p] = A[p], A[c]; v = pow(A[c][c], P - 2, P); A[c] = [x * v % P for x in A[c]]
        for i in range(n):
            if i != c and A[i][c]: f = A[i][c]; A[i] = [(x - f * y) % P for x, y in zip(A[i], A[c])]
    return [r[n:] for r in A]
mul = lambda v, T: [sum(v[k] * T[k][j] for k in range(len(v))) % P for j in range(len(T[0]))]
def sparse(r, N, k):
    x = [0] * N; [x.__setitem__(j, r.randrange(1, P)) for j in r.sample(range(N), k)]; return x
def part1(r, n):
    c = dict(worlds=0, prices=0, differ=0, supports_changed=0, blocks=0, block_add_broken=0, bridged=0, bridged_add_fails=0)
    while c["worlds"] < n:
        N = r.randint(4, 6); rows = [sparse(r, N, r.choice([1, 2, 3])) for _ in range(r.randint(N, N + 2))]; qs = [sparse(r, N, r.choice([1, 2])) for _ in range(2)]; ks = [sparse(r, N, 1) for _ in range(2)]
        T = [[r.randrange(P) for _ in range(N)] for _ in range(N)]
        if len(rank_basis(T)) < N: continue
        c["worlds"] += 1; tr = lambda vs: [mul(v, T) for v in vs]; R2, Q2, K2 = tr(rows), tr(qs), tr(ks)
        c["supports_changed"] += any(sup(a) != sup(b) for a, b in zip(rows, R2))
        for A in ([0], [1], [0, 1]):
            for K in ([], [0], [1], [0, 1]):
                a = price(rows, [qs[i] for i in A], [ks[i] for i in K])[0]; b = price(R2, [Q2[i] for i in A], [K2[i] for i in K])[0]; c["prices"] += 1; c["differ"] += a != b
        # two blocks without a common unknown
        n1, n2 = r.randint(2, 4), r.randint(2, 4); W = n1 + n2
        b1 = [sparse(r, n1, r.choice([1, 2])) + [0] * n2 for _ in range(n1 + 1)]; b2 = [[0] * n1 + sparse(r, n2, r.choice([1, 2])) for _ in range(n2 + 1)]
        q1 = sparse(r, n1, 1) + [0] * n2; q2 = [0] * n1 + sparse(r, n2, 1); f1, f2, f12 = price(b1 + b2, [q1])[0], price(b1 + b2, [q2])[0], price(b1 + b2, [q1, q2])[0]
        if None not in (f1, f2): c["blocks"] += 1; c["block_add_broken"] += f12 != f1 + f2
        br = b1 + b2 + [sparse(r, W, 1)[:0] or [r.randrange(1, P) if j in (r.randrange(n1), n1 + r.randrange(n2)) else 0 for j in range(W)]]
        g1, g2, g12 = price(br, [q1])[0], price(br, [q2])[0], price(br, [q1, q2])[0]
        if None not in (g1, g2): c["bridged"] += 1; c["bridged_add_fails"] += g12 != g1 + g2
    print("1 ", c, flush=True)
def broom(r, lengths, live):
    L = len(lengths); N = 1 + L + sum(lengths); rows = []; tag = []; at = 1 + L
    for i in range(L):
        a = [0] * N; a[0] = r.randrange(1, P); a[1 + i] = r.randrange(1, P); m = r.randrange(1, P)
        b = [x * m % P for x in a] if i != live else [0] * N
        if i == live:
            while True:
                b = [0] * N; b[0] = r.randrange(1, P); b[1 + i] = r.randrange(1, P)
                if (a[0] * b[1 + i] - a[1 + i] * b[0]) % P: break
        rows += [a, b]; tag += [("r", i), ("s", i)]; prev = 1 + i
        for _ in range(lengths[i]): x = [0] * N; x[prev] = r.randrange(1, P); x[at] = r.randrange(1, P); rows.append(x); tag.append(("pendant", i)); prev = at; at += 1
    return rows, tag, [1] + [0] * (N - 1)
def adversary(cands, order):
    """inspections until a live pair is certified; places in cands may be live; the adversary keeps every completed place dead until one is left"""
    seen = {}; open_ = set(cands); n = 0
    for (kind, i) in order:
        n += 1; seen[i] = seen.get(i, 0) + 1
        if i in open_ and seen[i] == 2:
            if len(open_) == 1: return n
            open_.discard(i)
    return None
def part2(r):
    c = dict(brooms=0, price_ok=0, plans_only_live=0, pendant_in_plan=0, all_dead_infinite=0)
    for _ in range(40):
        L = r.randint(2, 5); lengths = [r.randint(0, 2) for _ in range(L)]; live = r.randrange(L); rows, tag, q = broom(r, lengths, live); c["brooms"] += 1
        f = price(rows, [q], cap=3)[0]; c["price_ok"] += f == 2
        plans = [S for S in itertools.combinations(range(len(rows)), 2) if inspan(rank_basis([rows[i] for i in S]), q)]
        c["plans_only_live"] += all({tag[i][1] for i in S} == {live} and {tag[i][0] for i in S} == {"r", "s"} for S in plans) and len(plans) == 1
        c["pendant_in_plan"] += any(tag[i][0] == "pendant" for S in plans for i in S)
        rows2, _, _ = broom(r, lengths, -1); c["all_dead_infinite"] += price(rows2, [q], cap=4)[0] is None
    print("2 ", c, flush=True)
    for L, lengths in ((6, [0] * 6), (6, [0, 0, 0, 1, 1, 2]), (6, [0, 1, 2, 3, 4, 5]), (10, [0] * 4 + [1] * 3 + [2] * 3)):
        live_class = lengths[0]; cls = [i for i in range(L) if lengths[i] == live_class]; p = len(cls)
        orders = {"place by place": [(k, i) for i in range(L) for k in "rs"], "one reading of each first": [(k, i) for k in "rs" for i in range(L)],
                  "by lot": r.sample([(k, i) for i in range(L) for k in "rs"], 2 * L)}
        fresh = {n: adversary(range(L), o) for n, o in orders.items()}; twin = {n: adversary(cls, [x for x in o if x[1] in cls]) for n, o in orders.items()}
        avg = sum(adversary([cls[j]], [x for x in r.sample([(k, i) for i in cls for k in "rs"], 2 * p)]) for j in [r.randrange(p) for _ in range(2000)]) / 2000
        pl = lambda: [(k, i) for i in r.sample(cls, p) for k in "rs"]; avg2 = sum(adversary([cls[j]], pl()) for j in [r.randrange(p) for _ in range(2000)]) / 2000
        print(f"2  L = {L}, looks {lengths}: p = {p}; worst case without the twin {fresh}; with it {twin}; with it, live place by lot: mean {avg2:.2f} place by place in an order by lot (p + 1 = {p + 1}), {avg:.2f} readings by lot", flush=True)
def part3(r, n):
    c = dict(worlds=0, plan_axes=0, q_support_is_plan=0, prices_same=0)
    while c["worlds"] < n:
        N = r.randint(4, 6); rows = [sparse(r, N, r.choice([2, 3])) for _ in range(r.randint(N, N + 2))]; q = sparse(r, N, 2)
        f, S = price(rows, [q])
        if not f: continue
        c["worlds"] += 1; B = [list(s) for s in S]
        for j in range(N):
            e = [int(k == j) for k in range(N)]
            if len(rank_basis(B + [e])) > len(B): B.append(e)
        T = inv(B); S2 = [mul(s, T) for s in S]; q2 = mul(q, T); R2 = [mul(v, T) for v in rows]
        c["plan_axes"] += all(sup(s) == {j} for j, s in enumerate(S2)); c["q_support_is_plan"] += sup(q2) == set(range(f)); c["prices_same"] += price(R2, [q2])[0] == f
    print("3 ", c, flush=True)
if __name__ == "__main__":
    seed = int(sys.argv[1]); r = random.Random(seed); t0 = time.time()
    part1(r, 60); part2(r); part3(r, 60); print(f"{time.time() - t0:.0f} s")
