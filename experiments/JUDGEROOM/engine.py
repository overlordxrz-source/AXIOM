"""JUDGEROOM. A small engine that finds connections: two random terms over three unknown operations that always give the same answer. It describes a proposed pair (looks only at how the terms are written), checks it on
assignments in random order until refuted, or on all of them if true. A judge says from the description which pairs are worth checking. Descriptions: 24 plain ones, their opposites, and everything made by joining two or three.
engine.py practice | deciding"""
import sys, time, math, numpy as np
from itertools import product
from multiprocessing import Pool
LIB = {'add': lambda a, b, m: (a + b) % m, 'sub': lambda a, b, m: (a - b) % m, 'mul': lambda a, b, m: a * b % m, 'max': lambda a, b, m: np.maximum(a, b), 'min': lambda a, b, m: np.minimum(a, b), 'gap': lambda a, b, m: np.abs(a - b),
       'mean': lambda a, b, m: (a + b) // 2, 'twice': lambda a, b, m: (2 * a + b) % m, 'circle': lambda a, b, m: (a + b + a * b) % m, 'next': lambda a, b, m: (a + b + 1) % m, 'cap': lambda a, b, m: np.minimum(a + b, m - 1), 'drop': lambda a, b, m: np.maximum(a - b, 0),
       'first': lambda a, b, m: a, 'keepbig': lambda a, b, m: np.where(a > b, a, 0), 'mirror': lambda a, b, m: (2 * a - b) % m, 'minus': lambda a, b, m: (-a - b) % m, 'half': lambda a, b, m: (a * b + 1) % m, 'same': lambda a, b, m: np.where(a == b, a, 0)}
WORLDS = {'practice': [('add', 'mul', 'max', 5), ('min', 'max', 'gap', 6), ('sub', 'next', 'mean', 5), ('first', 'add', 'keepbig', 4), ('circle', 'mul', 'min', 5), ('cap', 'drop', 'max', 6)],
          'deciding': [('twice', 'add', 'same', 5), ('mirror', 'min', 'first', 5), ('minus', 'mul', 'sub', 5), ('half', 'max', 'cap', 5), ('mean', 'mirror', 'circle', 4), ('same', 'min', 'next', 6), ('drop', 'first', 'mul', 5), ('gap', 'circle', 'add', 4),
                       ('keepbig', 'max', 'minus', 5), ('cap', 'min', 'same', 6), ('sub', 'twice', 'first', 7), ('next', 'minus', 'max', 4)]}
SUPPLY, G = 60000, 1.0                                     # pairs per half of a world; price of proposing and describing one pair, in assignments
def term(r, n):
    if n == 0: return int(r.integers(3))
    l = int(r.integers(n)); return (int(r.integers(3)), term(r, l), term(r, n - 1 - l))
def value(t, X, ops): return X[t] if isinstance(t, int) else ops[t[0]][value(t[1], X, ops), value(t[2], X, ops)]
def facts(t):                                              # leaves, operations, depth, all parts
    if isinstance(t, int): return (t,), (), 0, frozenset([t])
    a, b = facts(t[1]), facts(t[2]); return a[0] + b[0], (t[0],) + a[1] + b[1], 1 + max(a[2], b[2]), a[3] | b[3] | {t}
def describe(s, t):
    (la, oa, da, pa), (lb, ob, db, pb) = facts(s), facts(t); big = lambda p: {x for x in p if not isinstance(x, int)}
    sw = lambda u: isinstance(u, tuple) and (u[0], u[2], u[1])
    return [len(oa) == len(ob), set(la) == set(lb), sorted(la) == sorted(lb), sorted(oa) == sorted(ob), set(oa) == set(ob), oa[:1] == ob[:1], la[0] == lb[0], la[-1] == lb[-1], la == lb, da == db, sw(s) == t, s in pb or t in pa, bool(big(pa) & big(pb)),
            len(set(la)) < len(la) and len(set(lb)) < len(lb), len(set(oa) | set(ob)) == 1, abs(len(oa) - len(ob)) == 1, len(set(la) | set(lb)) == 3, len(oa) + len(ob) <= 3, la[::-1] == lb,
            isinstance(s, tuple) and isinstance(t, tuple) and s[0] == t[0] and (s[1] == t[1] or s[2] == t[2]), isinstance(s, tuple) and isinstance(t, tuple) and s[0] == t[0] and (s[1] == t[2] or s[2] == t[1]),
            0 not in oa + ob, 1 not in oa + ob, 2 not in oa + ob]
NAMES = ['same length', 'same letters', 'same letter counts', 'same operation counts', 'same operations', 'same outer operation', 'same first letter', 'same last letter', 'same letter order', 'same depth', 'outer swap', 'one inside the other', 'shared part', 'both repeat a letter', 'one operation only', 'length differs by one', 'three letters', 'short', 'letters reversed',
         'one side equal', 'one side crossed', 'without op 1', 'without op 2', 'without op 3']
def world(w, seed):
    """for 2 x SUPPLY pairs: description, true or not, price of the check"""
    r = np.random.default_rng(seed); *o, m = w; a = np.arange(m); ops = [LIB[x](a[:, None] * np.ones(m, int), a[None] * np.ones((m, 1), int), m).astype(int) for x in o]; X = np.array(list(product(range(m), repeat=3))).T; N = m ** 3; D, T, P, U = [], [], [], []; memo = {}
    def val(t):
        if t not in memo: memo[t] = value(t, X, ops).astype(np.int8)
        return memo[t]
    while len(T) < 2 * SUPPLY:
        s, t = term(r, int(r.integers(1, 4))), term(r, int(r.integers(1, 4)))
        if s == t: continue
        u = val(s) != val(t); d = int(u.sum()); U.append(u); D.append(describe(s, t)); T.append(d == 0); P.append(N if d == 0 else (N + 1) / (d + 1))
    D = np.array(D, bool); return np.concatenate([D, ~D], 1).astype(np.float32), np.array(T), np.array(P, np.float32), N, np.array(U)
I2 = [(i, j) for i in range(48) for j in range(i + 1, 48) if j != i + 24]; SING = [(i, i) for i in range(48)]
def tables(D, w):                                          # weighted count of pairs for every description made of one, two or three plain ones: array [i, j, l]
    return np.stack([(D * (w * D[:, i])[:, None]).T @ D for i in range(48)])
MASK = np.zeros((48, 48, 48), bool)
for i in range(48):
    for j in range(i, 48):
        for l in range(j, 48):
            a = {i, j, l}
            if any(x + 24 in a for x in a): continue
            if (i < j < l) or (i < j == l) or (i == j == l): MASK[i, j, l] = True
KIND = np.zeros((48, 48, 48), int)                         # how many plain ones are joined
for i, j, l in np.argwhere(MASK): KIND[i, j, l] = len({i, j, l})
COUNT = [int((KIND == s).sum()) for s in (1, 2, 3)]; M = sum(COUNT)
def cost(n, t, f, k):                                      # price per true connection found if only pairs with the description are checked: n proposed in all, t true ones with it, f price of checking the false ones with it
    with np.errstate(divide='ignore', invalid='ignore'): return np.where(t > 0, k + (G * n + f) / np.maximum(t, 1e-9), np.inf)
def kl(a, b):
    with np.errstate(divide='ignore', invalid='ignore'): return np.where(a > 0, a * np.log(a / b), 0) + np.where(a < 1, (1 - a) * np.log((1 - a) / (1 - b)), 0)
def pick(tab, n, k, rule):
    """choose a description from a history of n checked pairs. naive: least price seen; trust: only those whose evidence exceeds the log of the number of descriptions tried; plain: naive among single ones"""
    t, a, f = tab; tot = t[0, 0, 0] + t[24, 24, 24]; c = cost(n, t, f, k); base = float(cost(n, tot, f[0, 0, 0] + f[24, 24, 24], k)); ok = MASK & (t > 0)
    if rule == 'plain': ok = ok & (KIND == 1)
    if rule.startswith('trust'): e = tot * kl(np.clip(t / tot, 0, 1), np.clip(a / n, 1e-9, 1)); ok = ok & (t / tot > a / n) & (e > math.log(M))
    c = np.where(ok, c, np.inf); i = np.unravel_index(np.argmin(c), c.shape)
    return (i if c[i] < base else None), c[i]
FINDS, DRAWS, PRIOR = (3, 10, 30, 100), 24, 10
def full(D, T, P): return tables(D, T * 1.), tables(D, np.ones(len(T))), tables(D, np.where(T, 0, P))
def tot(t): return float(t[0, 0, 0] + t[24, 24, 24])
def seen_before(a):                                        # what one finished world hands on: its tables per find, with prices as shares of a proof
    w, seed = a; D, T, P, N, U = world(w, seed); h = slice(0, SUPPLY); A = full(D[h], T[h], P[h]); q = tot(A[0]); return A[0] / q, A[1] / q, A[2] / q / N
def short_check(U):                                        # few assignments that refute every false pair seen: always the one that refutes most of what is left
    left, S = U, []
    while len(left): j = int(left.sum(0).argmax()); S.append(j); left = left[~left[:, j]]
    return S or [0]
def bill(keep, T, U, S, n):                                # price per true connection and share of wrong ones among the accepted, if the check is S only
    u = U[keep][:, S]; hit = u.any(1); steps = np.where(hit, u.argmax(1) + 1, len(S)).sum(); t = int(T[keep].sum()); acc = int((~hit).sum()); return (G * n + steps) / max(t, 1), 1 - t / max(acc, 1)
def one(a):
    """one world; old = tables of other worlds. For every rule and number of finds made before (history without a judge): price per true connection on the other half, as a share of the price without a judge"""
    w, seed, old = a; D, T, P, N, U = world(w, seed); h = SUPPLY; B = full(D[h:], T[h:], P[h:]); A = full(D[:h], T[:h], P[:h]); r = np.random.default_rng(seed + 99); base = float(cost(h, tot(B[0]), tot(B[2]), N)); test = np.where(MASK, cost(h, B[0], B[2], N) / base, np.inf); q = tot(A[0]); out = {}
    b = np.unravel_index(np.argmin(np.where(MASK, cost(h, A[0], A[2], N), np.inf)), MASK.shape); info = float(kl(np.clip(A[0][b] / q, 0, 1 - 1e-9), A[1][b] / h)); O = [np.mean([o[i] for o in old], 0) for i in range(3)]; O[2] = O[2] * N; put = lambda k, v: out.setdefault(k, []).append(v); keep = lambda i: D[h:][:, sorted(set(i))].all(1) if i is not None else np.ones(h, bool)
    i, _ = pick(O, tot(O[1]), N, 'naive'); carried = i
    for n in FINDS:
        for d in range(DRAWS):
            o = r.permutation(h); m = int(np.searchsorted(np.cumsum(T[o]), n)) + 1; o = o[:m]; tab = full(D[o], T[o], P[o]); mix = [t + PRIOR * x for t, x in zip(tab, O)]; c = {'plain': pick(tab, m, N, 'plain')[0], 'naive': pick(tab, m, N, 'naive')[0], 'experienced': pick(mix, m + PRIOR * tot(O[1]), N, 'naive')[0]}
            for k, i in c.items(): put((k, n), float(test[i]) if i is not None else 1.)
            if d < 8:
                S = short_check(U[o][~T[o]])
                for k, i, S in (('short check', None, S), ('experienced + short check', c['experienced'], S), ('random short check', None, list(r.choice(N, len(S), replace=False)))): v, e = bill(keep(i), T[h:], U[h:], S, h); put((k, n), v / base); put((k + ', wrong', n), e); put((k + ', length', n), len(S))
    return dict(w=w, p=q / h, N=N, bad=tot(A[2]) / (h - q), base=base, floor=(N + G * h / tot(B[0])) / base, best=b, best_cost=float(test[b]), need=math.log(M) / info, carried=float(test[carried]), ci=carried, out={k: np.array(v) for k, v in out.items()})
def words(i): return ' + '.join(NAMES[x] if x < 24 else 'NOT ' + NAMES[x - 24] for x in sorted(set(i)))
RULES = ('plain', 'naive', 'experienced', 'random short check', 'short check', 'experienced + short check')
if __name__ == '__main__':
    import engine
    t0 = time.time(); W = WORLDS[sys.argv[1]]; prac = sys.argv[1] == 'practice'
    with Pool(6) as P:
        L = P.map(engine.seen_before, [(w, 11 + i) for i, w in enumerate(WORLDS['practice'])], 1); Z = P.map(engine.one, [(w, (11 if prac else 211) + i, [l for j, l in enumerate(L) if not prac or j != i]) for i, w in enumerate(W)], 1)
    for z in Z:
        print(f"{' '.join(map(str, z['w'])):<22} true 1 in {1 / z['p']:.0f}, proof {z['N']}, refuting {z['bad']:.2f}; without judge {z['base']:.0f} = 1; perfect judge {z['floor']:.2f}; best of {M} {z['best_cost']:.2f} ({words(z['best'])}), finds needed by formula {z['need']:.1f}; carried over alone {z['carried']:.2f} ({words(z['ci'])})")
        for k in RULES: print(f'    {k:<26}', *(f"after {n}: {z['out'][k, n].mean():.2f}" + (f" ({z['out'][k + ', length', n].mean():.0f} steps, {100 * z['out'][k + ', wrong', n].mean():.1f}% wrong)" if 'short' in k else f" (worst tenth {np.quantile(z['out'][k, n], .9):.2f})") for n in FINDS))
    r = np.random.default_rng(0); q = r.integers(0, len(Z), (4000, len(Z))); f = lambda v: f'{np.mean(v):.3f} [{np.quantile(np.array(v)[q].mean(1), .025):.3f},{np.quantile(np.array(v)[q].mean(1), .975):.3f}]'
    print('MEAN OVER WORLDS, ranges draw worlds again: perfect judge', f([z['floor'] for z in Z]), '| best of all descriptions', f([z['best_cost'] for z in Z]), '| carried over alone', f([z['carried'] for z in Z]))
    for k in RULES: print(f'    {k:<26}', *(f"after {n}: {f([z['out'][k, n].mean() for z in Z])}" + (f" {100 * np.mean([z['out'][k + ', wrong', n].mean() for z in Z]):.1f}% wrong" if 'short' in k else '') for n in FINDS))
    print('    combined minus perfect judge', *(f"after {n}: {f([z['out']['experienced + short check', n].mean() - z['floor'] for z in Z])}" for n in FINDS))
    print('    wrong share, learned check: found, foretold steps/(steps + finds)', *(f"after {n}: {np.mean([z['out']['short check, wrong', n].mean() for z in Z]):.3f}, {np.mean([z['out']['short check, length', n].mean() / (n + z['out']['short check, length', n].mean()) for z in Z]):.3f}" for n in FINDS), '| random minus learned', *(f"after {n}: {f([z['out']['random short check, wrong', n].mean() - z['out']['short check, wrong', n].mean() for z in Z])}" for n in FINDS))
    print('    naive minus experienced   ', *(f"after {n}: {f([z['out']['naive', n].mean() - z['out']['experienced', n].mean() for z in Z])}" for n in FINDS)); print(f'{time.time() - t0:.0f} s')
