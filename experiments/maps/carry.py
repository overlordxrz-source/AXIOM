"""Which part of its experience should a system carry over? Design and stop rule: research/preregistrations/MAPS1.md. python experiments/maps/carry.py LANGUAGE LIVES | read
One LIFE: ten kinds of rule in some order. For each kind the system draws rules until one works (expected number of draws exact: 1 / chance of success). The rule found is used for learning, then wiped; only word frequencies (or, arm 'edit', the stored rules) go on to the next kind. The bill is ALL draws of the life, so practice is charged by itself.
Arms: fresh | everything (all words, fixed strength 10) | whole (all words, one strength, chosen by its own experience) | parts (a strength for each word group, chosen the same way from the same menu) | half (random half of the groups, strength as in whole) | hedge (half fresh, half everything) | edit (redraw some places of a stored rule; how many chosen the same way) | told (strength per group chosen by looking at the answer: upper limit).
'Chosen by its own experience': the strength that best predicts the finds of each kind from the finds of all the OTHER kinds seen so far."""
import sys, numpy as np
sys.path.insert(0, 'experiments/maps'); from kinds import SIGN, KINDS
SIZE = {'o': 3, 'd': 5, 'od': 15, 'n': 3, 'k': 3, 'end': 2, 'leaf': 4, 'op': 5, 'i': 4}; AT, W = {}, 0
for g, m in SIZE.items(): AT[g] = slice(W, W + m); W += m
BOOK = {'words': ['o', 'd', 'n', 'k', 'end', 'leaf', 'op', 'i'], 'pair': ['od', 'n', 'k', 'end', 'leaf', 'op', 'i']}; MENU = [np.inf, 30., 10., 3., 1.]; EDIT = [1., .6, .3, .1]
def act_words(e):                                                                     # -1 drop, 0..3 a leaf, 4..83 an operation on two leaves, 84..87 cut
    v = np.zeros(W); k = 2 if e < 0 else 1 if e >= 84 else 0; v[AT['k'].start + k] += 1
    if k == 1: v[AT['i'].start + e - 84] += 1
    elif k == 0 and e < 4: v[AT['end'].start] += 1; v[AT['leaf'].start + e] += 1
    elif k == 0: q = e - 4; v[AT['end'].start + 1] += 1; v[AT['op'].start + q // 16] += 1; v[AT['leaf'].start + q // 4 % 4] += 1; v[AT['leaf'].start + q % 4] += 1
    return v
ACT = np.array([act_words(e) for e in range(-1, 88)])
def load(lang):
    R = np.load(f'scratch/maps/kinds_{lang}.npz')['rows']; T = []
    for k in range(10):
        x = R[R[:, 0] == k]; C = np.zeros((len(x), W)); i = np.arange(len(x)); C[i, AT['o'].start + x[:, 1]] = C[i, AT['d'].start + x[:, 2]] = C[i, AT['od'].start + 5 * x[:, 1] + x[:, 2]] = C[i, AT['n'].start + x[:, 3] - 1] = 1
        p = x[:, 4]; C += (p >= 1)[:, None] * ACT[x[:, 5] + 1] * 1. + (p >= 2)[:, None] * ACT[x[:, 6] + 1] + ACT[0]; T.append((x, C))
    return T
def prior(ns): f = np.concatenate([np.full(m, 1 / m) for m in SIZE.values()]); f[AT['o']] = [1 / ns] * ns + [1e-12] * (3 - ns); f[AT['od']] = [1 / ns / 5] * 5 * ns + [1e-12] * 5 * (3 - ns); return f
def freq(c, S, f, groups):                                                            # S: strength of the start per group
    P = f.copy()
    for g in groups:
        s = S[g]; a = AT[g]
        if np.isfinite(s): P[a] = (f[a] * s + c[a]) / (s + c[a].sum())
    return P
def chance(C, P, groups): m = np.concatenate([np.arange(W)[AT[g]] for g in groups]); return np.exp(C[:, m] @ np.log(P[m]))
def choose(finds, f, groups):                                                         # score[g][s]: how well strength s on the other kinds predicts this kind's words
    A = np.array(finds); tot = A.sum(0); score = {g: np.zeros(len(MENU)) for g in groups}
    for x in A:
        for i, s in enumerate(MENU):
            P = freq(tot - x, dict.fromkeys(groups, s), f, groups)
            for g in groups: score[g][i] += x[AT[g]] @ np.log(P[AT[g]])
    return score
def slot(eq, mu, f): return (1 - mu) * eq + mu * f
def edited(X, st, mu, ns, book):                                                      # chance that redrawing each place of stored rule st with chance mu gives a rule that begins like the rows of X
    o, d, n, *a = st; q = slot((X[:, 1] == o) & (X[:, 2] == d), mu, 1 / ns / 5) if book == 'pair' else slot(X[:, 1] == o, mu, 1 / ns) * slot(X[:, 2] == d, mu, 1 / 5); q = q * slot(X[:, 3] == n, mu, 1 / 3); p = X[:, 4]
    kind = lambda e: np.where(e < 0, 2, np.where(e >= 84, 1, 0)); base = lambda e: np.where(e < 0, 1., np.where(e >= 84, 1 / 4, np.where(e < 4, .5 / 4, .5 / 80)))
    for j in range(3):
        e = np.where(p > j, X[:, 5 + min(j, 1)], -1); live = p >= j; s = a[j] if j < len(a) else None
        if s is None: r = base(e) / 3
        else: same = kind(e) == kind(np.array(s)); r = slot(same, mu, 1 / 3) * np.where(same & (e >= 0), slot(e == s, mu, base(e)), base(e))
        q = q * np.where(live, r, 1.)
    return q
def draw_tail(x, P, g):                                                               # the actions after 'drop' are drawn too: they do nothing, but the learner sees their words
    out = [int(e) for e in x[5:5 + x[4]]] + [-1]; pick = lambda s: g.choice(SIZE[s], p=P[AT[s]] / P[AT[s]].sum())
    while len(out) < x[3]:
        k = pick('k'); out.append(-1 if k == 2 else 84 + pick('i') if k == 1 else pick('leaf') if pick('end') == 0 else 4 + 16 * pick('op') + 4 * pick('leaf') + pick('leaf'))
    return out
def order(g, how):
    if how == 'random': return g.permutation(10)
    key = [(k[0] if how == 'exits' else k[1]) for k in KINDS]; b = list(dict.fromkeys(key)); g.shuffle(b); return [k for x in b for k in g.permutation([i for i in range(10) if key[i] == x])]
ARMS = ['fresh', 'everything', 'whole', 'parts', 'half', 'hedge', 'edit', 'told']
def life(T, ns, book, how, seed, scramble=False):
    g0 = np.random.default_rng([seed, 1]); o = order(g0, how); f = prior(ns); G = BOOK[book]; bill = np.zeros((len(ARMS), 10)); sel = np.zeros((len(G), len(MENU)))
    maps = []
    for k in range(10):                                                               # control: every kind has its own private names for the words, so nothing is shared
        m = np.arange(W)
        if scramble:
            po, pd = np.concatenate([g0.permutation(ns), np.arange(ns, 3)]), g0.permutation(5); m[AT['o']] = AT['o'].start + po; m[AT['d']] = AT['d'].start + pd; m[AT['od']] = AT['od'].start + (5 * po[:, None] + pd[None]).ravel()
            for s in ('n', 'k', 'end', 'leaf', 'op', 'i'): m[AT[s]] = AT[s].start + g0.permutation(SIZE[s])
        maps.append(m)
    for ai, arm in enumerate(ARMS):
        if arm == 'edit' and scramble: continue
        g = np.random.default_rng([seed, 2]); finds, store = [], []                   # the same luck for every arm as far as possible
        for t, k in enumerate(o):
            X, C0 = T[k]; C = np.zeros_like(C0); C[:, maps[k]] = C0; tot = np.sum(finds, 0) if finds else np.zeros(W); P = f; q = None
            if finds and arm != 'fresh':
                if arm in ('everything', 'hedge'): P = freq(tot, dict.fromkeys(G, 10.), f, G)
                elif arm in ('whole', 'parts', 'half') and len(finds) > 1:
                    sc = choose(finds, f, G); w = MENU[int(np.argmax(sum(sc.values())))]
                    if arm == 'whole': S = dict.fromkeys(G, w)
                    elif arm == 'parts': S = {s: MENU[int(np.argmax(sc[s]))] for s in G}
                    else: keep = set(g0.permutation(len(G))[:(len(G) + 1) // 2]); S = {s: w if i in keep else np.inf for i, s in enumerate(G)}
                    P = freq(tot, S, f, G)
                    if arm == 'parts' and t == 9:
                        for i, s in enumerate(G): sel[i, MENU.index(S[s])] += 1
                elif arm == 'told':
                    S = dict.fromkeys(G, np.inf)
                    for _ in range(2):
                        for s in G: S[s] = max(MENU, key=lambda z: chance(C, freq(tot, {**S, s: z}, f, G), G).sum())
                    P = freq(tot, S, f, G)
                elif arm == 'edit':
                    mu = 1.
                    if len(store) > 1:
                        L = []
                        for z in EDIT:
                            v = 0.
                            for j, s in enumerate(store): row = np.array([[0, s[0], s[1], s[2], len(s) - 4, *([e for e in s[3:-1]] + [-1, -1])[:2]]]); v += np.log(np.mean([edited(row, u, z, ns, book)[0] for i, u in enumerate(store) if i != j]))
                            L.append(v)
                        mu = EDIT[int(np.argmax(L))]
                    q = np.mean([edited(X, u, mu, ns, book) for u in store], 0)
            if q is None: q = chance(C, P, G); q = (q + chance(C, f, G)) / 2 if arm == 'hedge' else q
            bill[ai, t] = 1 / q.sum(); i = g.choice(len(X), p=q / q.sum()); x = X[i]; inv = np.empty(W); inv[:] = P[maps[k]]
            acts = draw_tail(x, inv, g); c = np.zeros(W); c[AT['o'].start + x[1]] = c[AT['d'].start + x[2]] = c[AT['od'].start + 5 * x[1] + x[2]] = c[AT['n'].start + x[3] - 1] = 1; c += sum(ACT[e + 1] for e in acts)
            y = np.zeros(W); y[maps[k]] = c; finds.append(y); cut = acts.index(-1) + 1; store.append([x[1], x[2], x[3], *acts[:cut]])
    return bill, sel
if __name__ == '__main__' and sys.argv[1] != 'read':
    lang, n = sys.argv[1], int(sys.argv[2]); T = load(lang); ns = len(SIGN[lang])
    for book in BOOK:
        for how in ('random', 'exits', 'goal', 'scrambled'):
            for s in range(int(sys.argv[3]) if len(sys.argv) > 3 else 0, (int(sys.argv[3]) if len(sys.argv) > 3 else 0) + n):
                b, sel = life(T, ns, book, 'random' if how == 'scrambled' else how, s, how == 'scrambled')
                for a, r in zip(ARMS, b): print('B', lang, book, how, s, a, *(f'{z:.1f}' for z in r))
                if how == 'random': print('S', lang, book, s, *(f'{g}:{MENU[int(np.argmax(v))]}' for g, v in zip(BOOK[book], sel)))
elif __name__ == '__main__':
    import glob, collections
    D, Q = collections.defaultdict(dict), collections.defaultdict(collections.Counter)
    for fn in sorted(glob.glob('scratch/maps/carry_*.txt')):
        for l in open(fn):
            x = l.split()
            if x[0] == 'B': D[tuple(x[1:4])].setdefault(x[5], {})[int(x[4])] = list(map(float, x[6:]))
            elif x[0] == 'S':
                for y in x[4:]: a, b = y.split(':'); Q[x[1], x[2], a][b] += 1
    g = np.random.default_rng(0)
    for c, d in D.items():
        s = sorted(d['fresh']); B = {a: np.array([d[a][i] for i in s]) for a in ARMS}; tot = {a: v.sum(1) for a, v in B.items()}; I = g.integers(0, len(s), (2000, len(s)))
        print('==', *c, f'({len(s)} lives) mean draws for the whole life:', ' '.join(f'{a} {tot[a].mean():.0f}' for a in ARMS if tot[a].mean() > 0))
        def ratio(a, b): q = tot[a][I].mean(1) / tot[b][I].mean(1); return f'{a}/{b} {tot[a].mean() / tot[b].mean():.2f} [{np.percentile(q, 2.5):.2f}, {np.percentile(q, 97.5):.2f}]'
        print('  ', ' | '.join(ratio('parts', b) for b in ('fresh', 'whole', 'everything', 'half', 'hedge', 'edit', 'told') if tot[b].mean() > 0)); print('   last three kinds, mean draws:', ' '.join(f'{a} {B[a][:, 7:].mean():.0f}' for a in ARMS if tot[a].mean() > 0))
    for k, v in Q.items(): print('chosen strength at the tenth kind', *k, dict(v.most_common()))
