"""local.py SEED: cheap relations are local (LOCAL_LINKS.md).   exact, modulo a large prime
G = readings and unknowns, a reading joined to the unknowns it contains. dist(q, q') = fewest readings on a chain from an unknown of q to one of q'.
1 worlds by lot (sparse readings): every cheapest plan S of q, with q, is connected; a search over connected sets grown from q finds f(q);
  number of sets looked at against (e (D - 1))^k; pairs that save lie within dist <= f(q1, q2); groups of three: price adds over parts more than f(Q) apart.
  Controls: a plan with one far reading added must test disconnected; additivity over parts that merely share no unknown must fail sometimes.
2 exact cover with every thing in exactly 3 triples: t = sum of all things costs B iff a cover exists.
3 long sparse worlds (a path of unknowns): the same checks where distances are large; an example where dist exceeds both single prices."""
import itertools, math, random, sys, time
from realize import P, rank_basis
from shared import price, inspan
sup = lambda v: {i for i, x in enumerate(v) if x}
def connected(sets):
    sets = [set(s) for s in sets]; seen = {0}; todo = [0]
    while todo:
        i = todo.pop()
        for j in range(len(sets)):
            if j not in seen and sets[i] & sets[j]: seen.add(j); todo.append(j)
    return len(seen) == len(sets)
def dist(rows, A, B):
    """fewest readings on a chain from unknowns A to unknowns B"""
    if A & B: return 0
    reach, d, fr = set(A), 0, set(A)
    while fr:
        d += 1; new = set()
        for r in rows:
            s = sup(r)
            if s & fr: new |= s - reach
        if new & B: return d
        reach |= new; fr = new
    return math.inf
def grow(rows, q, size):
    """all connected sets of readings that, with q, form a connected set; up to size readings"""
    S = [sup(r) for r in rows]; Q = sup(q); out = {frozenset()}; layer = {frozenset()}
    for _ in range(size):
        nxt = set()
        for T in layer:
            touch = Q.union(*[S[i] for i in T]) if T else Q
            for i in range(len(rows)):
                if i not in T and S[i] & touch: nxt.add(T | {i})
        out |= nxt; layer = nxt
    return out
def world(r):
    N = r.randint(7, 11); M = r.randint(N, N + 3); w = r.choice([2, 3, 3]); rows = []
    for _ in range(M): x = [0] * N; [x.__setitem__(j, r.randrange(1, P)) for j in r.sample(range(N), w)]; rows.append(x)
    return N, rows, w
def question(r, N):
    q = [0] * N; [q.__setitem__(j, r.randrange(1, P)) for j in r.sample(range(N), r.choice([1, 1, 2]))]; return q
def part1(r, t0, T):
    c = dict(worlds=0, questions=0, plans=0, plan_disconnected=0, local_wrong=0, pairs=0, saving_pairs=0, saving_far=0, beyond_max=0, triples=0, add_broken=0, ctrl_far_detected=0, ctrl_far_tried=0, ctrl_add_fails=0)
    worst = 0; mx = (0, None)
    while time.time() - t0 < T:
        N, rows, w = world(r); D = max(sum(1 for b in rows if sup(a) & sup(b)) - 1 for a in rows) + 1
        qs = [question(r, N) for _ in range(3)]; f = [price(rows, [q], cap=7)[0] for q in qs]
        if None in f: continue
        c["worlds"] += 1
        for q, fq in zip(qs, f):
            c["questions"] += 1
            for S in itertools.combinations(range(len(rows)), fq):
                B = rank_basis([rows[i] for i in S])
                if inspan(B, q):
                    c["plans"] += 1; c["plan_disconnected"] += not connected([sup(q)] + [sup(rows[i]) for i in S])
                    far = [i for i in range(len(rows)) if dist(rows, sup(q).union(*[sup(rows[j]) for j in S]), sup(rows[i])) > 1]
                    if far: c["ctrl_far_tried"] += 1; c["ctrl_far_detected"] += not connected([sup(q)] + [sup(rows[i]) for i in S + (far[0],)])
            G = grow(rows, q, fq); found = min((len(T) for T in G if inspan(rank_basis([rows[i] for i in T]), q)), default=None)
            c["local_wrong"] += found != fq
            Dq = max(D, sum(1 for b in rows if sup(b) & sup(q)))
            bound = sum((math.e * max(Dq - 1, 1)) ** k for k in range(fq + 1)); worst = max(worst, len(G) / bound)
        for i, j in itertools.combinations(range(3), 2):
            fij = price(rows, [qs[i], qs[j]], cap=10)[0]; c["pairs"] += 1; sv = f[i] + f[j] - fij; d = dist(rows, sup(qs[i]), sup(qs[j]))
            if sv > 0:
                c["saving_pairs"] += 1; c["saving_far"] += d > fij; c["beyond_max"] += d > max(f[i], f[j])
                if d - max(f[i], f[j]) > mx[0]: mx = (d - max(f[i], f[j]), (f[i], f[j], fij, d))
        fQ = price(rows, qs, cap=12)[0]; c["triples"] += 1
        def parts(L):
            lab = list(range(3))
            for i, j in itertools.combinations(range(3), 2):
                if dist(rows, sup(qs[i]), sup(qs[j])) <= L:
                    a, b = lab[i], lab[j]; lab = [a if x == b else x for x in lab]
            return [[qs[k] for k in range(3) if lab[k] == g] for g in set(lab)]
        c["add_broken"] += fQ != sum(price(rows, p, cap=12)[0] for p in parts(fQ))
        c["ctrl_add_fails"] += fQ != sum(price(rows, p, cap=12)[0] for p in parts(0))
    print("1 ", c, "| largest count / (e (D-1))^k sum:", round(worst, 3), "| largest dist - max(f1, f2) among saving pairs:", mx, flush=True)
def part3(r, t0, T):
    """long sparse worlds: unknowns on a path, readings of two neighbours, one or two readings of a single unknown, perhaps a chord"""
    c = dict(worlds=0, pairs=0, saving_pairs=0, saving_far=0, beyond_max=0, plan_disconnected=0, add_broken=0); big = (0, None)
    while time.time() - t0 < T:
        N = r.randint(7, 10); g = lambda: r.randrange(1, P); rows = []
        for i in range(N - 1): x = [0] * N; x[i] = g(); x[i + 1] = g(); rows.append(x)
        for i in r.sample(range(N), r.choice([1, 1, 2])): x = [0] * N; x[i] = g(); rows.append(x)
        if r.random() < .5: x = [0] * N; [x.__setitem__(j, g()) for j in r.sample(range(N), 2)]; rows.append(x)
        qs = [[g() if j == i else 0 for j in range(N)] for i in r.sample(range(N), 3)]; f = [price(rows, [q])[0] for q in qs]; c["worlds"] += 1
        for q, fq in zip(qs, f):
            for S in itertools.combinations(range(len(rows)), fq):
                if inspan(rank_basis([rows[i] for i in S]), q): c["plan_disconnected"] += not connected([sup(q)] + [sup(rows[i]) for i in S])
        for i, j in itertools.combinations(range(3), 2):
            fij = price(rows, [qs[i], qs[j]])[0]; c["pairs"] += 1; d = dist(rows, sup(qs[i]), sup(qs[j]))
            if f[i] + f[j] > fij:
                c["saving_pairs"] += 1; c["saving_far"] += d > fij; c["beyond_max"] += d > max(f[i], f[j])
                if d - max(f[i], f[j]) > big[0]: big = (d - max(f[i], f[j]), dict(f1=f[i], f2=f[j], joint=fij, dist=d))
        fQ = price(rows, qs)[0]; lab = list(range(3))
        for i, j in itertools.combinations(range(3), 2):
            if dist(rows, sup(qs[i]), sup(qs[j])) <= fQ: a_, b_ = lab[i], lab[j]; lab = [a_ if x == b_ else x for x in lab]
        c["add_broken"] += fQ != sum(price(rows, [qs[k] for k in range(3) if lab[k] == h])[0] for h in set(lab))
    print("3 ", c, "| largest dist - max(f1, f2) among saving pairs:", big, flush=True)
    # the example of the note: arms of A and B readings, one reading of the middle unknown alone
    for A, B in ((3, 3), (4, 3), (5, 4)):
        N = A + B + 1; rows = []
        for i in range(N - 1): x = [0] * N; x[i] = r.randrange(1, P); x[i + 1] = r.randrange(1, P); rows.append(x)
        x = [0] * N; x[A] = 1; rows.append(x); q1 = [1] + [0] * (N - 1); q2 = [0] * (N - 1) + [1]
        print(f"3  arms {A} and {B}: f1 = {price(rows, [q1])[0]}, f2 = {price(rows, [q2])[0]}, together {price(rows, [q1, q2])[0]}, dist = {dist(rows, sup(q1), sup(q2))}", flush=True)
def part2(r, B, draws):
    ok = covers = 0
    for k in range(draws):
        while True:   # 3B things, 3B triples, every thing in exactly 3
            pts = [v for v in range(3 * B) for _ in range(3)]; r.shuffle(pts); tri = [tuple(sorted(pts[3 * i:3 * i + 3])) for i in range(3 * B)]
            if all(len(set(t)) == 3 for t in tri) and len(set(tri)) == 3 * B: break
        rows = [[int(v in t) for v in range(3 * B)] for t in tri]; tq = [1] * (3 * B)
        cover = any(len(set().union(*[set(tri[i]) for i in S])) == 3 * B for S in itertools.combinations(range(3 * B), B))
        fq = price(rows, [tq], cap=3 * B)[0]; covers += cover; ok += (fq == B) == cover and fq >= B
    print(f"2  B = {B}: f(t) = B exactly when an exact cover exists, and never below B: {ok} of {draws} instances ({covers} with a cover)", flush=True)
if __name__ == "__main__":
    seed = int(sys.argv[1]); r = random.Random(seed); t0 = time.time()
    if seed == 1: part2(r, 3, 30); part2(r, 4, 12)
    part1(r, time.time(), 30 if seed > 1 else 20); part3(r, time.time(), 25); print(f"{time.time() - t0:.0f} s")
