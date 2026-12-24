"""Do the exact chances of carry.py agree with real drawing? python experiments/maps/test_carry.py"""
import sys, numpy as np; sys.path.insert(0, 'experiments/maps'); import carry as K, kinds as M
g = np.random.default_rng(7); worst = 0.
for lang in ('equal', 'full', 'wide'):
    T = K.load(lang); ns = len(M.SIGN[lang]); f = K.prior(ns)
    for book, G in K.BOOK.items(): print(lang, book, 'fresh, one draw in:', [round(1 / K.chance(C, f, G).sum()) for _, C in T], '| edit with everything redrawn, one in:', [round(1 / K.edited(X, [0, 2, 3, 5, -1], 1., ns, book).sum()) for X, _ in T[:3]])
    for book, G in K.BOOK.items():                                                    # a builder that knows a lot, and one stored rule, drawn from for real: rule must be in the list of rules that work
        k = 1; X, C = T[k]; good = {tuple(x[1:]) for x in X}; fin = [C[i] for i in g.integers(0, len(X), 12)]; P = K.freq(np.sum(fin, 0), dict.fromkeys(G, 3.), f, G); st = [int(X[0][1]), int(X[0][2]), int(X[0][3]), *[int(e) for e in X[0][5:5 + X[0][4]]], -1]; n = 40000
        w = lambda s: int(g.choice(K.SIZE[s], p=P[K.AT[s]] / P[K.AT[s]].sum()))
        def act(): k = w('k'); return -1 if k == 2 else 84 + w('i') if k == 1 else w('leaf') if w('end') == 0 else 4 + 16 * w('op') + 4 * w('leaf') + w('leaf')
        def plain(): k = g.integers(3); return -1 if k == 2 else 84 + int(g.integers(4)) if k == 1 else plain_x()
        def plain_x(): return int(g.integers(4)) if g.random() < .5 else 4 + int(g.integers(80))
        def edit(mu):
            r = lambda: g.random() < mu
            if book == 'pair': o, d = (int(g.integers(ns)), int(g.integers(5))) if r() else st[:2]
            else: o, d = int(g.integers(ns)) if r() else st[0], int(g.integers(5)) if r() else st[1]
            m = int(g.integers(3)) + 1 if r() else st[2]; a = []
            for j in range(m):
                if 3 + j >= len(st): a.append(plain()); continue
                s = st[3 + j]; ks = 2 if s < 0 else 1 if s >= 84 else 0; k = int(g.integers(3)) if r() else ks
                a.append(-1 if k == 2 else (s if k == ks and not r() else 84 + int(g.integers(4))) if k == 1 else (s if k == ks and not r() else plain_x()))
            return o, d, m, a
        def key(o, d, m, a):
            if -1 not in a: return None
            p = a.index(-1); return (o, d, m, p, *(a[:p] + [-1, -1])[:2])
        def drawn(): 
            if book == 'pair': o, d = divmod(w('od'), 5)
            else: o, d = w('o'), w('d')
            m = w('n') + 1; return o, d, m, [act() for _ in range(m)]
        for nm, how, q in (('builder', drawn, K.chance(C, P, G).sum()), ('edit .3', lambda: edit(.3), K.edited(X, st, .3, ns, book).sum())):
            h = sum(key(*how()) in good for _ in range(n)) / n; z = (h - q) / np.sqrt(q * (1 - q) / n); worst = max(worst, abs(z)); print(f'   {lang} {book} {nm}: exact {q:.4f}, drawn {h:.4f} (z {z:+.1f})')
print('largest deviation', round(worst, 1), 'standard errors over 12 comparisons'); assert worst < 3.5
