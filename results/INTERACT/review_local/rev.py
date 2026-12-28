"""Reviewer's own checks of LOCAL_LINKS.md (Theorems 11, 12).  Written independently of experiments/interact/local.py.
Arithmetic modulo p = 2^61 - 1.  With weights in {-2..2} and matrices of at most 14 rows, every minor is below p in
absolute value (Hadamard), so ranks and span tests are those over the rationals (exact).  Mode 'gen' uses random
residues mod p: then the world is over the field F_p (the theorems are field-free).
usage: python3 rev.py SEED SECONDS"""
import itertools, math, random, sys, time
P = (1 << 61) - 1

def reduce_into(basis, v):
    """basis: list of (pivot, row) in insertion order, each row zero at earlier pivots; fraction-free (no inverses)"""
    v = list(v)
    for p, b in basis:
        c = v[p]
        if c:
            e = b[p]; v = [(x * e - c * y) % P for x, y in zip(v, b)]
    return v

def make_basis(rows):
    B = []
    for r in rows:
        v = reduce_into(B, r)
        p = next((i for i, x in enumerate(v) if x), None)
        if p is not None:
            B.append((p, v))
    return B

def spans(rows, qs):
    B = make_basis(rows)
    return all(not any(reduce_into(B, q)) for q in qs)

sup = lambda v: frozenset(i for i, x in enumerate(v) if x % P)

def price(rows, qs, cap=14, allplans=False):
    """fewest readings spanning all qs (brute force); optionally all cheapest plans (index tuples)"""
    idx = range(len(rows))
    for k in range(0, min(cap, len(rows)) + 1):
        found = [S for S in itertools.combinations(idx, k) if spans([rows[i] for i in S], qs)]
        if found:
            return (k, found) if allplans else (k, found[0])
    return (None, []) if allplans else (None, None)

def dist(rows, A, B):
    """fewest readings on a chain from an unknown of A to an unknown of B; 0 if they share one (BFS on readings)"""
    A, B = set(A), set(B)
    if A & B:
        return 0
    S = [sup(r) for r in rows]
    level = [i for i in range(len(rows)) if S[i] & A]; seen = set(level); d = 1
    while level:
        if any(S[i] & B for i in level):
            return d
        nxt = []
        for i in level:
            for j in range(len(rows)):
                if j not in seen and S[i] & S[j]:
                    seen.add(j); nxt.append(j)
        level = nxt; d += 1
    return math.inf

def connected_with(rows, S, qsup):
    """is {q} + S connected in G?  (bipartite readings-unknowns; q joined to its unknowns)"""
    nodes = [set(qsup)] + [set(sup(rows[i])) for i in S]
    seen = {0}; todo = [0]
    while todo:
        a = todo.pop()
        for b in range(len(nodes)):
            if b not in seen and nodes[a] & nodes[b]:
                seen.add(b); todo.append(b)
    return len(seen) == len(nodes)

def components(rows, S):
    S = list(S); comp = []; left = set(S)
    while left:
        a = left.pop(); c = {a}; todo = [a]
        while todo:
            x = todo.pop()
            for y in list(left):
                if sup(rows[x]) & sup(rows[y]):
                    left.discard(y); c.add(y); todo.append(y)
        comp.append(sorted(c))
    return comp

def decomposition_ok(rows, S, q, N):
    """q in span(S)  <=>  q vanishes off the components' unknowns and each restriction lies in its component's span"""
    lhs = spans([rows[i] for i in S], [q])
    comps = components(rows, S); U = set().union(*[sup(rows[i]) for i in S]) if S else set()
    rhs = all(q[j] % P == 0 for j in range(N) if j not in U)
    for c in comps:
        Uc = set().union(*[sup(rows[i]) for i in c])
        qc = [q[j] if j in Uc else 0 for j in range(N)]
        rhs = rhs and spans([rows[i] for i in c], [qc])
    return lhs == rhs

# ---------- local search: own enumeration of connected node sets of H containing the root ----------
def H_adj(rows, qsups):
    """H: readings 0..M-1 and root node M (all questions of the group merged); edges: share an unknown / touch the group"""
    M = len(rows); S = [sup(r) for r in rows]; Qs = frozenset().union(*qsups)
    adj = {i: set() for i in range(M + 1)}
    for i in range(M):
        for j in range(i + 1, M):
            if S[i] & S[j]:
                adj[i].add(j); adj[j].add(i)
        if S[i] & Qs:
            adj[i].add(M); adj[M].add(i)
    return adj

def connected_sets(adj, root, maxreadings):
    """all connected sets containing root with at most maxreadings other nodes; counted per size (simple extension + dedup)"""
    by = {0: {frozenset([root])}}
    for k in range(1, maxreadings + 1):
        nxt = set()
        for T in by[k - 1]:
            frontier = set().union(*[adj[x] for x in T]) - T
            for y in frontier:
                nxt.add(T | {y})
        by[k] = nxt
    return by

def local_price(rows, qs, cap):
    adj = H_adj(rows, [sup(q) for q in qs]); root = len(rows)
    by = connected_sets(adj, root, cap)
    for k in range(cap + 1):
        for T in by[k]:
            if spans([rows[i] for i in T if i != root], qs):
                return k, by, adj
    return None, by, adj

def tree_count(n, D):
    """connected sets with n nodes containing a fixed node, in the infinite D-regular tree: D/((D-2)n+2) * C((D-1)n, n-1)"""
    if n == 1:
        return 1
    if D == 1:
        return 1 if n == 2 else 0
    return D * math.comb((D - 1) * n, n - 1) // ((D - 2) * n + 2)

# ---------- worlds ----------
def weight(r, mode):
    if mode == 'pm1':
        return r.choice([1, -1]) % P
    if mode == 'small':
        return r.choice([1, -1, 2, -2]) % P
    return r.randrange(1, P)

def mixed_world(r):
    N = r.randint(6, 10); M = r.randint(N - 1, N + 3); mode = r.choice(['pm1', 'pm1', 'small', 'gen']); rows = []
    for _ in range(M):
        if rows and r.random() < .15:            # repeated reading: same row, a multiple, or the same support re-weighted
            base = r.choice(rows); kind = r.random()
            if kind < .4:
                rows.append(list(base))
            elif kind < .7:
                rows.append([(-x) % P for x in base])
            else:
                rows.append([weight(r, mode) if x else 0 for x in base])
            continue
        w = r.choice([1, 2, 2, 3, 3, 4]); x = [0] * N
        for j in r.sample(range(N), w):
            x[j] = weight(r, mode)
        rows.append(x)
    return N, rows, mode

def mixed_question(r, N, mode):
    q = [0] * N
    for j in r.sample(range(N), r.choice([1, 1, 2, 2, 3])):
        q[j] = weight(r, mode if mode != 'gen' else 'pm1')
    return q

def long_world(r):
    """sparse long worlds: a path or a cycle of unknowns, readings of 2 or 3 consecutive unknowns, a few single readings,
    sometimes chords and a branch; weights +-1 or generic; questions of 1 or 2 unknowns"""
    N = r.randint(7, 11); mode = r.choice(['pm1', 'gen']); rows = []; span_w = r.choice([2, 2, 3])
    cyc = r.random() < .3
    last = N if cyc else N - span_w + 1
    for i in range(last):
        x = [0] * N
        for t in range(span_w):
            x[(i + t) % N] = weight(r, mode)
        rows.append(x)
    for i in r.sample(range(N), r.choice([1, 1, 2, 3])):
        x = [0] * N; x[i] = weight(r, mode); rows.append(x)
    for _ in range(r.choice([0, 0, 1, 2])):
        x = [0] * N
        for j in r.sample(range(N), 2):
            x[j] = weight(r, mode)
        rows.append(x)
    if r.random() < .3:
        rows.append(list(r.choice(rows)))       # a repeated reading
    return N, rows, mode

def long_question(r, N, mode):
    q = [0] * N
    for j in r.sample(range(N), r.choice([1, 1, 1, 2])):
        q[j] = weight(r, mode if mode != 'gen' else 'pm1')
    return q

def clusters(rows, qs, L):
    lab = list(range(len(qs)))
    for i, j in itertools.combinations(range(len(qs)), 2):
        if dist(rows, sup(qs[i]), sup(qs[j])) <= L:
            a, b = lab[i], lab[j]; lab = [a if x == b else x for x in lab]
    return [[qs[k] for k in range(len(qs)) if lab[k] == g] for g in set(lab)]

def ball(rows, qsup, R):
    """readings r whose shortest chain from q, r itself counted, has at most R readings (= dist(q, supp r) + 1 <= R)"""
    return [i for i in range(len(rows)) if dist(rows, qsup, sup(rows[i])) + 1 <= R]

def run(seed, T):
    r = random.Random(seed); t0 = time.time()
    c = {k: 0 for k in ['worlds', 'mixed', 'long', 'questions', 'plans', 'plan_disc', 'decomp_tests', 'decomp_bad',
                        'local_q', 'local_q_wrong', 'local_Q', 'local_Q_wrong', 'count_over_tree', 'tree_over_e',
                        'pairs', 'saving', 'dist_gt_f12', 'dist_eq_f12', 'dist_gt_max', 'groups', 'add_fQ_bad',
                        'add_sum_bad', 'add_fQm1_bad', 'ctrl_add0_fail', 'ball_tests', 'ball_bad', 'ballm1_tests', 'ballm1_differs']}
    worst_ratio = 0.0; best_gap = None; best_gap_max = None
    while time.time() - t0 < T:
        if r.random() < .5:
            N, rows, mode = mixed_world(r); qs = [mixed_question(r, N, mode) for _ in range(3)]; c['mixed'] += 1
        else:
            N, rows, mode = long_world(r); qs = [long_question(r, N, mode) for _ in range(3)]; c['long'] += 1
        fs = []; ok = True
        for q in qs:
            f, plans = price(rows, [q], cap=8, allplans=True)
            if f is None:
                ok = False; break
            fs.append((f, plans))
        if not ok:
            continue
        c['worlds'] += 1
        for q, (f, plans) in zip(qs, fs):
            c['questions'] += 1
            for S in plans:
                c['plans'] += 1; c['plan_disc'] += not connected_with(rows, S, sup(q))
            # decomposition on random subsets (any S, not only plans)
            for _ in range(3):
                S = [i for i in range(len(rows)) if r.random() < .5]
                c['decomp_tests'] += 1; c['decomp_bad'] += not decomposition_ok(rows, S, q, N)
            # local search for one question
            k, by, adj = local_price(rows, [q], f)
            c['local_q'] += 1; c['local_q_wrong'] += k != f
            D = max(len(a) for a in adj.values())
            for kk in range(f + 1):
                cnt = len(by[kk]); tb = tree_count(kk + 1, D); eb = (math.e * max(D - 1, 0)) ** kk
                c['count_over_tree'] += cnt > tb; c['tree_over_e'] += tb > eb * (1 + 1e-9)
            tot = sum(len(by[kk]) for kk in range(f + 1)); eb = sum((math.e * max(D - 1, 0)) ** kk for kk in range(f + 1))
            if eb > 0:
                worst_ratio = max(worst_ratio, tot / eb)
            # point 4: the ball of radius f(q) decides f and the cheapest plans; radius f(q)-1 control
            Bf = ball(rows, sup(q), f); sub = [rows[i] for i in Bf]
            f2, plans2 = price(sub, [q], cap=f, allplans=True)
            mapped = sorted(tuple(sorted(Bf[i] for i in S)) for S in plans2)
            c['ball_tests'] += 1; c['ball_bad'] += (f2 != f) or (mapped != sorted(plans))
            if f >= 1:
                Bm = ball(rows, sup(q), f - 1); f3, _ = price([rows[i] for i in Bm], [q], cap=f)
                c['ballm1_tests'] += 1; c['ballm1_differs'] += f3 != f
        f1s = [f for f, _ in fs]
        for i, j in itertools.combinations(range(3), 2):
            f12, _ = price(rows, [qs[i], qs[j]], cap=12)
            if f12 is None:
                continue
            c['pairs'] += 1; d = dist(rows, sup(qs[i]), sup(qs[j]))
            if f12 < f1s[i] + f1s[j]:
                c['saving'] += 1; c['dist_gt_f12'] += d > f12; c['dist_eq_f12'] += d == f12
                c['dist_gt_max'] += d > max(f1s[i], f1s[j])
                g = d - f12
                if best_gap is None or g > best_gap[0]:
                    best_gap = (g, dict(f1=f1s[i], f2=f1s[j], f12=f12, dist=d, mode=mode))
                g2 = d - max(f1s[i], f1s[j])
                if best_gap_max is None or g2 > best_gap_max[0]:
                    best_gap_max = (g2, dict(f1=f1s[i], f2=f1s[j], f12=f12, dist=d, mode=mode))
        fQ, _ = price(rows, qs, cap=12)
        if fQ is None:
            continue
        c['groups'] += 1
        pr = lambda part: price(rows, part, cap=12)[0]
        c['add_fQ_bad'] += fQ != sum(pr(p) for p in clusters(rows, qs, fQ))
        c['add_sum_bad'] += fQ != sum(pr(p) for p in clusters(rows, qs, sum(f1s)))
        c['add_fQm1_bad'] += fQ != sum(pr(p) for p in clusters(rows, qs, fQ - 1))
        c['ctrl_add0_fail'] += fQ != sum(pr(p) for p in clusters(rows, qs, 0))
        # group local search, all three questions merged into one node
        k, by, adj = local_price(rows, qs, fQ)
        c['local_Q'] += 1; c['local_Q_wrong'] += k != fQ
        D = max(len(a) for a in adj.values())
        for kk in range(fQ + 1):
            c['count_over_tree'] += len(by[kk]) > tree_count(kk + 1, D)
    print(seed, c, '| worst count/sum (e(D-1))^k:', round(worst_ratio, 3), '| max dist - f12 among saving pairs:', best_gap,
          '| max dist - max(f1,f2):', best_gap_max, f'| {time.time() - t0:.0f} s', flush=True)

if __name__ == '__main__':
    run(int(sys.argv[1]), float(sys.argv[2]))
