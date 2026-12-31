"""PROPOSE1, lives. A life = many worlds one after another; each has three operations never met before (random formulas), nameless. Every arm starts with nothing and is billed for everything. Two bills: checks (one operation on one assignment) and thinking (one look-up or score).
Arms: sorting (no learning); textbook laws, then sorting; own laws by frequency, then sorting; own laws by likeness (which past world, in which roles, does this one resemble by the answers so far?), then sorting; told the best laws (floor).
life.py freeze | practice | deciding"""
import sys, time, math; from world import *; from room import book, greedy; from multiprocessing import Pool
WORLDS, FOREIGN, KEEP, EPS = 20, 5, 300, .05; Q = (.8, .95, .99); OPP, VAP = list(permutations(range(3))), list(permutations(range(3)))
def permuted():
    M = np.zeros((6, 6, T), int)
    for i, p in enumerate(OPP):
        for j, v in enumerate(VAP):
            m = M[i, j]; m[:3] = v
            for n in (1, 2, 3): s = np.arange(start[n], start[n + 1]); m[s] = TAB[np.array(p)[OP[s]], m[L[s]], m[R[s]]]
    return M
PM = permuted()
def schema(s, t): return min(tuple(sorted((int(PM[i, j, s]), int(PM[i, j, t])))) for i in range(6) for j in range(6))
def formula(r, m, d=2):
    """a random operation: a formula in a and b with up to three steps"""
    a, b = np.meshgrid(np.arange(m), np.arange(m), indexing='ij')
    def f(d):
        if d == 0 or r.random() < .25: return [a, b, np.full((m, m), int(r.integers(m)))][r.choice(3, p=[.45, .45, .1])]
        x, y = f(d - 1), f(d - 1); return [lambda: (x + y) % m, lambda: x * y % m, lambda: np.maximum(x, y), lambda: np.minimum(x, y), lambda: (x - y) % m, lambda: np.abs(x - y), lambda: np.minimum(x + y, m - 1), lambda: np.where(x == y, x, 0), lambda: (x + y) // 2][int(r.integers(9))]()
    return f(d)
def foreign(r, m, d=2):
    """another family, no step in common with formula(): bits, divisors, powers, whole division, choices"""
    a, b = np.meshgrid(np.arange(m), np.arange(m), indexing='ij')
    def f(d):
        if d == 0 or r.random() < .25: return [a, b][int(r.integers(2))]
        x, y = f(d - 1), f(d - 1); return [lambda: (x & y) % m, lambda: (x | y) % m, lambda: (x ^ y) % m, lambda: np.gcd(x, y) % m, lambda: np.lcm(x, y) % m, lambda: x ** y % m, lambda: x // np.maximum(y, 1), lambda: np.where(x % 2 == 0, x, y), lambda: np.where(x == 0, y, x)][int(r.integers(9))]()
    return f(d)
class Made(World):
    def __init__(w, r, met, formula=formula):
        while True:
            m = int(r.integers(4, 7)); A = []
            while len(A) < 3:
                t = formula(r, m); k = (m, t.tobytes()); k2 = (m, t.T.copy().tobytes())
                if len(np.unique(t)) > 1 and k not in met and k2 not in met: met |= {k, k2}; A.append(t)
            w.N = m ** 3; X = np.array(list(product(range(m), repeat=3)))[r.permutation(w.N)].T; V = np.zeros((T, w.N), np.int8); V[:3] = X
            for n in (1, 2, 3):
                s = slice(start[n], start[n + 1])
                for o in range(3): k = np.arange(s.start, s.stop)[OP[s] == o]; V[k] = A[o][V[L[k]], V[R[k]]]
            w.V = V; _, w.true = np.unique(V, axis=0, return_inverse=True); w.true = w.true.ravel(); w.goal = T - len(np.unique(w.true)); w.names = ('made',) * 3; w.reset()
            if w.goal >= 1000: return                      # worlds with hardly any connection are left out
def orbit(s, t): return list(dict.fromkeys(tuple(sorted((int(PM[i, 0, s]), int(PM[i, 0, t])))) for i in range(6)))
def shape(t): return (-1,) if t < 3 else (SIZE[L[t]], SIZE[R[t]])
def kind(t):                                               # a term seen from afar: how long, which form, how many letters, operations, repeats
    ls = leaves(t); o = set(); st = [t]
    while st:
        u = st.pop()
        if u >= 3: o.add(int(OP[u])); st += [L[u], R[u]]
    return (int(SIZE[t]),) + tuple(int(x) for x in shape(t)) + (int((ls > 0).sum()), len(o), int(t >= 3 and L[t] == R[t]))
KIND = [kind(t) for t in range(T)]
class Store:
    """what a learner keeps: its own laws without names with running counts, how each kind of term paid, and the drawers of past worlds"""
    def __init__(k): k.law, k.past, k.known, k.spent, k.kinds, k.think, k.here, k.wrong = {}, [], 0., 0., {}, 0, {}, False
    def note(k, t, gain, price):
        for D in (k.kinds, k.here): e = D.setdefault(WRONG[KIND[t]] if k.wrong else KIND[t], [0., 0.]); e[0] += gain; e[1] += price
        k.think += 1
    def end(k, w):
        k.past.append(w.cls.copy()); k.known += w.known(); k.spent += w.bill; last = (0, 0.); c = w.cls
        for e in k.law.values(): e['true'] += sum(c[a] == c[b] for a, b in e['orbit']); e['seen'] += len(e['orbit']); k.think += len(e['orbit'])
        for (s, t), (b, q) in zip(w.laws, w.curve[1:]):
            z = schema(s, t)
            if z not in k.law: o = orbit(*z); k.law[z] = dict(orbit=o, true=sum(p[a] == p[b] for p in k.past for a, b in o), seen=len(o) * len(k.past), gain=[], price=[]); k.think += len(o) * len(k.past)
            k.law[z]['gain'].append(q - last[1]); k.law[z]['price'].append(max(b - last[0], 1)); last = (b, q)
    def candidates(k, theta):                              # own laws that promise more per price than the average of life so far times theta
        C = []; k.think += len(k.law)
        if not k.past: return C
        for z, e in k.law.items(): p = (e['true'] + .1) / (e['seen'] + 1); g, ct = np.mean(e['gain']), np.mean(e['price']); C.append((p * g / (p * ct + (1 - p) * 6 + 1), z, p, g, ct))
        C.sort(reverse=True); return [c for c in C if c[0] > theta * k.known / k.spent][:KEEP]
    def order(k):                                          # kinds of terms by what they paid in life so far (a list by kind is made once in a life); kinds never met keep the average
        k.think += T if not k.past else len(MEMBERS); m = k.known / max(k.spent, 1); v = {q: (a + m * 300) / (b + 300) for q, (a, b) in k.kinds.items()}
        return [t for q in sorted(MEMBERS, key=lambda q: -v.get(q, m)) for t in MEMBERS[q]] if k.past else range(T)
    def adapt(k, carry):                                   # the same, but choosing again after every 20 terms by what the kinds paid in this world; carry: life so far counts as 3,000 of price
        k.think += T if not k.past else len(MEMBERS); old = {q: (a, b) for q, (a, b) in k.kinds.items()} if carry else {}; m = k.known / max(k.spent, 1); left = {q: list(reversed(x)) for q, x in MEMBERS.items()}; k.here = {}
        if carry and not k.past: old = {}
        while left:
            A, B = sum(a for a, _ in k.here.values()), sum(b for _, b in k.here.values()); mean = (A + m * 3000 if carry else A + 1e-6) / (B + 3000 if carry else B + 1)
            def v(q):
                a, b = k.here.get(q, (0., 0.)); x, y = old.get(q, (0., 0.)); f = 3000 / y if y > 3000 else 1.; return (a + x * f + mean * 300) / (b + y * f + 300)
            q = max(left, key=lambda q: (v(q), -q[0], -q[3])); k.think += len(left)
            for _ in range(min(20, len(left[q]))): yield left[q].pop()
            if not left[q]: del left[q]
MEMBERS = {}
for t in range(T): MEMBERS.setdefault(KIND[t], []).append(t)
_r = np.random.default_rng(5); BYSIZE = sorted(range(T), key=lambda t: (SIZE[t], _r.random())); LETTERS = sorted(range(T), key=lambda t: (SIZE[t], KIND[t][3], KIND[t][4])); LETTERS2 = sorted(range(T), key=lambda t: (KIND[t][3], SIZE[t], KIND[t][4]))
_k = list(MEMBERS); WRONG = dict(zip(_k, [_k[i] for i in _r.permutation(len(_k))]))     # control: what a kind paid is written down under another kind
def frequency(w, k, theta):
    for v, z, *_ in k.candidates(theta):
        for i in k.law[z]['orbit']:
            if w.known() < Q[-1]: w.ask(*i); k.think += 1
def likeness(w, k, theta):
    C = k.candidates(theta / 4)
    if not C: return
    I, P0, G, CT = [], [], [], []
    for v, z, p, g, ct in C:
        for a in k.law[z]['orbit']: I.append(a); P0.append(p); G.append(g); CT.append(ct)
    I, P0, G, CT = np.array(I), np.array(P0), np.array(G), np.array(CT); tr = np.array([(c[PM[i, 0, I[:, 0]]] == c[PM[i, 0, I[:, 1]]]) for c in k.past for i in range(6)], float); W = np.ones(len(tr)); w0 = 1.; live = np.ones(len(I), bool); floor = theta * k.known / k.spent; k.think += tr.size
    while live.any() and w.known() < Q[-1]:
        p = (w0 * P0 + W @ tr) / (w0 + W.sum()); v = np.where(live, p * G / (p * CT + (1 - p) * 6 + 1), -1); i = int(v.argmax()); k.think += len(W) * int(live.sum())
        if v[i] < floor: break
        s, t = I[i]; w.ask(int(s), int(t)); y = w.cls[s] == w.cls[t]; live[i] = False; W *= np.where(tr[:, i] == y, 1, EPS); w0 *= P0[i] if y else 1 - P0[i]; k.think += len(W); z = max(W.max(), w0); W, w0 = W / z, w0 / z
def frozen():
    import json, os; f = '../../results/PROPOSE1/frozen_order.json'; return [t for q in json.load(open(f)) for t in MEMBERS[tuple(q)]] if os.path.exists(f) else range(T)
FIXED = {'random within size': lambda: BYSIZE, 'few letters first': lambda: LETTERS, 'letters before size': lambda: LETTERS2, 'frozen best order': frozen}
ARMS = {'own laws': (frequency, None), 'kinds': (None, 'order'), 'kinds, mislabelled': (None, 'wrong'), 'this world only': (None, 'fresh'), 'kinds, adapting': (None, 'adapt')}
def upto(w): return [next((x for x, q in w.curve if q >= a - 1e-9), w.bill) for a in Q]
def live(a):
    seed, arms = a; r = np.random.default_rng(seed); met = set(); K = {}; out = []
    for n in range(WORLDS + FOREIGN):
        w = Made(r, met, formula if n < WORLDS else foreign); row = dict(N=w.N, goal=w.goal)
        sort_terms(w, range(T), Q[-1]); row['sorting'] = upto(w) + [0]; laws = w.laws; row['laws'] = len(laws)
        w.reset(); book(w); sort_terms(w, range(T), Q[-1]); row['textbook'] = upto(w) + [0]
        w.reset(); greedy(w, laws); row['told'] = upto(w) + [0]
        for name, f in FIXED.items(): w.reset(); sort_terms(w, f(), Q[-1]); row[name] = upto(w) + [0]
        for name in arms:
            f, how = ARMS[name]; k = K.setdefault(name, Store()); k.wrong = how == 'wrong'; w.reset(); k.think = 0
            if f: f(w, k, 1.)
            o = range(T) if how is None else k.order() if how in ('order', 'wrong') else k.adapt(how == 'adapt'); sort_terms(w, o, Q[-1], k.note if how else None)
            if f: k.end(w)
            else: k.past.append(0); k.known += w.known(); k.spent += w.bill
            row[name] = upto(w) + [k.think]
        out.append(row)
    return (out, K['kinds'].kinds, K['kinds'].known / K['kinds'].spent) if arms == ['kinds'] else out
if __name__ == '__main__':
    import json
    t0 = time.time(); prac = sys.argv[1] == 'practice'; seeds = range(100, 106) if prac or sys.argv[1] == 'show' else range(500, 520)
    if sys.argv[1] == 'freeze':                            # the best fixed order anyone could supply here: what six other lives found out about kinds
        with Pool(6) as P: Z = P.map(live, [(s, ['kinds']) for s in range(200, 206)], 1)
        m = np.mean([z[2] for z in Z]); v = {q: (sum(z[1].get(q, (0, 0))[0] for z in Z) + m * 300) / (sum(z[1].get(q, (0, 0))[1] for z in Z) + 300) for q in MEMBERS}; o = sorted(MEMBERS, key=lambda q: -v[q]); json.dump(o, open('../../results/PROPOSE1/frozen_order.json', 'w')); print('(size, left, right, letters, operations, both halves equal):', o[:12], '... last', o[-6:], len(o), f'{time.time() - t0:.0f} s'); sys.exit()
    with Pool(6) as P: Z = P.map(live, [(s, list(ARMS)) for s in seeds], 1)
    A = [a for a in Z[0][0] if a not in ('N', 'goal', 'laws')]; X = {a: np.array([[r[a] for r in z] for z in Z], float) for a in A}; np.savez_compressed(f'../../results/PROPOSE1/{sys.argv[1]}.npz', **X, info=np.array([[(r['N'], r['goal'], r['laws']) for r in z] for z in Z]))
    print(f'{len(Z)} lives of {WORLDS} worlds and {FOREIGN} of another family. Geometric mean of bill / bill of sorting; worlds 1-5, 6-10, 11-20, other family; ranges draw lives again')
    B = np.random.default_rng(0).integers(0, len(Z), (4000, len(Z))); S = (slice(0, 5), slice(5, 10), slice(10, 20), slice(20, None)); rng = lambda v: f'{np.exp(v.mean()):.2f} [{np.exp(np.quantile(v[B].mean(1), .025)):.2f}, {np.exp(np.quantile(v[B].mean(1), .975)):.2f}]'
    bill = lambda a, j, c: X[a][:, :, j] + c * X[a][:, :, 3]
    for j, q in enumerate(Q):
        print(f'known {q:.0%}, sorting pays {X["sorting"][:, 10:20, j].mean():.0f}, other family {X["sorting"][:, 20:, j].mean():.0f}')
        for a in A[1:]:
            d, e = (np.log(bill(a, j, c) / bill('sorting', j, 0)) for c in (0, 1)); print(f'    {a:<20} checks only', ' '.join(f'{np.exp(d[:, s].mean()):.2f}' for s in S), '  all charged', ' '.join(f'{np.exp(e[:, s].mean()):.2f}' for s in S), f'  thinking {X[a][:, 10:20, 3].mean():.0f}')
    lr = lambda a, b, j, c, s: (np.log(bill(a, j, c)) - np.log(bill(b, j, c)))[:, s].mean(1); R = 'random within size'; print('RULES (bill to 95%)')
    print('1 kinds / random order, worlds 11-20, all charged', rng(lr('kinds', R, 1, 1, S[2])), '| checks only', rng(lr('kinds', R, 1, 0, S[2])))
    print('2 own laws / sorting, worlds 11-20, all charged', rng(lr('own laws', 'sorting', 1, 1, S[2])), '| checks only', rng(lr('own laws', 'sorting', 1, 0, S[2])))
    print('3 kinds / random order, other family, all charged', rng(lr('kinds', R, 1, 1, S[3])), '| checks only', rng(lr('kinds', R, 1, 0, S[3])), '| frozen order, checks', rng(lr('frozen best order', R, 1, 0, S[3])))
    print('4 kinds / frozen order, worlds 11-20, checks only', rng(lr('kinds', 'frozen best order', 1, 0, S[2])))
    print('5 whole bill of a life, worlds 1-20 summed, learning included: kinds / random order', rng(np.log(bill('kinds', 1, 1)[:, :20].sum(1) / bill(R, 1, 1)[:, :20].sum(1))), '| typical world 1-20', rng(lr('kinds', R, 1, 1, slice(0, 20))))
    print('  floor: told / kinds, worlds 11-20, all charged', rng(lr('told', 'kinds', 1, 1, S[2])), '| 99%: kinds / random', rng(lr('kinds', R, 2, 1, S[2])), '| 80%:', rng(lr('kinds', R, 0, 1, S[2]))); print(f'{time.time() - t0:.0f} s')
