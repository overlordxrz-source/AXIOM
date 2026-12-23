"""Controls for never.c. Every line prints counts; any FAIL stops."""
import sys, numpy as np, itertools, collections; sys.path.insert(0, 'experiments/never'); import never as N
rng = np.random.default_rng(5); bad = 0
def say(name, ok, info=''):
    global bad; bad += not ok; print(('ok   ' if ok else 'FAIL ') + name + ' ' + str(info), flush=True)
# 1. known longest runs of machines that stop (steps, the stopping move counted): 6, 21, 107
for n, T, want in ((2, 60, 6), (3, 200, 21), (4, 400, 107)):
    m, b, st = N.list_machines(n, T); say(f'longest run, {n} states = {want}', st['longest'] == want, st)
    if n < 4: globals()[f'M{n}'] = m
# 2. number of automata, small sizes, against listing by brute force
def brute(k):
    s = set()
    for t in itertools.product(range(k), repeat=2 * k):
        if t[0]: continue
        idx, order = {0: 0}, [0]
        for x in order:
            for w in (0, 1):
                if t[2 * x + w] not in idx: idx[t[2 * x + w]] = len(order); order.append(t[2 * x + w])
        if len(order) == k: s.add(tuple(idx[t[2 * x + w]] for x in order for w in (0, 1)))
    return s
for k in (1, 2, 3, 4): a = N.automata(k); say(f'automata with {k} classes', {tuple(int(v) for v in r) for r in a} == brute(k), len(a))
# 3. a second checker, written differently: naive fixed point over sets of facts, no worklist
def slow(tr, d):
    n = len(tr) // 2; und = lambda q, s: tr[2 * q + s] < 0; nodes = {(0, 0, 0, None)}; left = {(0, 0, 0)}; right = set()      # left: (from, symbol, to); right: (context, below)
    while True:
        n2, l2, r2 = set(nodes), set(left), set(right)
        for a, q, s, c in nodes:
            if und(q, s): return 0
            x = int(tr[2 * q + s]); w, q2 = x & 1, x >> 2
            if x & 2:
                a2 = int(d[2 * a + w]); l2.add((a, w, a2))
                if c is None: n2.add((a2, q2, 0, None))
                else: n2 |= {(a2, q2, c[3], below) for c1, below in right if c1 == c}
            else:
                for f, y, t in left:
                    if t == a: c1 = (f, q2, y, w); n2.add((f, q2, y, c1)); r2.add((c1, c))
        if (n2, l2, r2) == (nodes, left, right): return 1
        nodes, left, right = n2, l2, r2
A = {k: N.automata(k) for k in (1, 2, 3, 4)}; agree = tot = pos = 0
pool = np.concatenate([M2 if len(M2) < 200 else M2[rng.permutation(len(M2))[:200]]] ); P3 = M3[rng.permutation(len(M3))[:260]]
for tr in list(pool) + list(P3):
    for k in (1, 2, 3):
        d = A[k][rng.integers(len(A[k]))]; r = N.closure(tr, d)[0]; z = slow(tr, d); agree += r == z; tot += 1; pos += r
say('fast checker = slow checker', agree == tot and 0 < pos < tot, f'{agree} of {tot}, proofs among them {pos}')
# 4. soundness: machines that stop are never "proved". Random tables with one to three undefined moves, run for real.
halt = never_ = wrong = prov = 0; ds = [N.automata(k) for k in (2, 3)] + [A[4][rng.permutation(len(A[4]))[:60]]]
for _ in range(4000):
    n = int(rng.integers(2, 6)); tr = (rng.integers(0, 2, 2 * n) | rng.integers(0, 2, 2 * n) << 1 | rng.integers(0, n, 2 * n) << 2).astype(np.int8); tr[rng.permutation(2 * n)[:int(rng.integers(1, 4))]] = -1; t = N.stops(tr, 3000); h = t >= 0; halt += h
    for side in (0, 1):
        for d in ds: ok, _m = N.check(tr[None], d, side); wrong += int(h and ok.any()); prov += int((not h) and ok.any())
        k = int(rng.integers(1, 5)); ok = N.closure(N.mirror(tr) if side else tr, N.suffix(k))[0]; wrong += int(h and ok)
say('no stopping machine is ever proved', wrong == 0 and halt > 1000 and prov > 200, f'{halt} stop, wrong proofs {wrong}, proofs among the others {prov}')
# 5. refinement keeps proofs: if A or B proves it, the product does
viol = n_ = gain = 0
for tr in M3[rng.permutation(len(M3))[:3000]]:
    a, b = (A[k][rng.integers(len(A[k]))] for k in rng.integers(2, 5, 2)); ra, rb = N.closure(tr, a)[0], N.closure(tr, b)[0]; rp = N.closure(tr, N.product(a, b))[0]; n_ += 1; viol += (ra or rb) and not rp; gain += rp and not ra and not rb
say('a refinement of a proof is a proof', viol == 0 and gain > 0, f'{n_} pairs, violations {viol}; neither alone but the product: {gain}')
# 6. loop detector: never on a machine that stops later; agrees with long runs
r, c = N.loops(M3, 300); say('loops, 3 states', True, dict(collections.Counter(r.tolist())))
w = sum(int(N.loops(tr[None], 40)[0][0] > 0 and N.stops(tr, 5000) >= 0) for tr in M3[rng.permutation(len(M3))[:4000]]); say('no loop claimed for a machine that stops', w == 0, w)
m, k, w_ = N.sample(5, 3000, 7, 400000); late = m[k > 18]; tl = k[k > 18]; claims = sum(int(N.loops(tr[None], T)[0][0] > 0) for tr, t in zip(late, tl) for T in range(6, int(t) - 1)); say('no loop claimed on machines that stop later (5 states, stops after more than 18 steps, every shorter look tried)', claims == 0 and len(late) > 300, f'{claims} claims, {len(late)} machines, {int((tl - 7).sum())} looks, latest stop {k.max()}')
c1 = N.parse('1RB1LB_1LA0LC_---1LD_1RD0RA'); say('the 4-state champion runs 107 steps', N.stops(c1, 500) == 106, N.stops(c1, 500) + 1)
wr = sum(int(N.closure(N.mirror(tr) if s_ else tr, d)[0]) for tr in late[:60] for s_ in (0, 1) for d in A[4][::8]); say('no late-stopping machine is ever proved', wr == 0, f'{wr} of {60 * 2 * len(A[4][::8])}')
print('ALL OK' if not bad else f'{bad} FAILED')
