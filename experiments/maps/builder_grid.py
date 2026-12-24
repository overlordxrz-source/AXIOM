"""After review: which part of the builder's gain and loss comes from the language, which from the builder's own bookkeeping? python experiments/maps/builder_grid.py SEED LANGUAGE | read
Languages: full (= < >), wide (= and 'at most', 'at least': same base rate, dead ends spelled with the word 1), equal (= only). Practice as in builder.py (4,000 draws on ordinary maps). Then the rules are wiped and one of these is kept:
words: every word on its own (builder.py) | pair: condition and number remembered as ONE choice | condition: words, but only of the condition | actions: words, but only of the actions.
The last count takes 'exactly 2' and 'fewer than 3' as the same rule: on the test maps no cell has fewer than 2 exits (error found by the second check; the first version counted only 'exactly 2')."""
import sys, random; sys.path.insert(0, 'experiments/maps')
if sys.argv[1] != 'read':
    from rules import *
    from collections import Counter
    lang = sys.argv[2]; W = {'o': {'full': '=<>', 'wide': '=[]', 'equal': '='}[lang], 'd': range(5), 'n': (1, 2, 3), 'k': ('join', 'link', 'cut', 'drop'), 'end': (True, False), 'leaf': 'ab01', 'op': ('+', '-', '*', 'max', 'min'), 'i': range(4)}
    W['od'] = [(o, d) for o in W['o'] for d in W['d']]; plain = lambda o, d: ('<', d + 1) if o == '[' else ('>', d - 1) if o == ']' else (o, d)
    def fresh(): return {s: [4., 6.] if s == 'end' else [15 / len(w) if s == 'od' else 5.] * len(w) for s, w in W.items()}
    def draw(P, pair=False):
        use = []
        def pick(s): x = r.choices(W[s], P[s])[0]; use.append((s, x)); return x
        def expr(k): return pick('leaf') if k == 0 or pick('end') else (pick('op'), expr(k - 1), expr(k - 1))
        def act(): k = pick('k'); return 'drop' if k == 'drop' else ('cut', pick('i')) if k == 'cut' else ('join', expr(2)) if k == 'join' else ('link', pick('i'), pick('i'), expr(2))
        o, d = pick('od') if pair else (pick('o'), pick('d'))
        if not pair: use.append(('od', (o, d)))
        return (plain(o, d), [act() for _ in range(pick('n'))]), use
    def learn(uses, only=None):
        P, C = fresh(), Counter(u for use in uses for u in use); return {s: [p + (C[s, x] if only is None or s in only else 0) for p, x in zip(P[s], W[s])] for s in W}
    seed(f'{sys.argv[1]}{lang}'); n = 40000; hit = [u for x, u in (draw(fresh()) for _ in range(4000)) if good(x)]
    for a, P, j in (('fresh', fresh(), False), ('words', learn(hit), False), ('pair', learn(hit), True), ('condition', learn(hit, ('o', 'd')), False), ('actions', learn(hit, ('n', 'k', 'end', 'leaf', 'op', 'i')), False)):
        F = [x for x in (draw(P, j)[0] for _ in range(n)) if corridor(x)]; print('ARM', lang, sys.argv[1], a, n, len(F), sum(x[0] == ('=', 2) for x in F), sum(x[0] in (('=', 2), ('<', 3)) for x in F), flush=True)
else:
    d = {}; g = random.Random(0)
    for l in open('results/MAPS/builder_grid.txt'): x = l.split(); d.setdefault(x[1], {}).setdefault(x[2], {})[x[3]] = (int(x[5]), int(x[6]), int(x[4]), int(x[7]))
    for lang, e in d.items():
        s = sorted(e)
        for j, nm in ((3, 'two-exit rule, both spellings'), (1, 'two-exit rule, only as = 2'), (0, 'any sound rule')):
            for a in ('words', 'pair', 'condition', 'actions'):
                f = lambda t: sum(e[i][a][j] for i in t) / max(1, sum(e[i]['fresh'][j] for i in t)); q = sorted(f(g.choices(s, k=len(s))) for _ in range(4000)); N = sum(e[i]['fresh'][2] for i in s); x, y = (sum(e[i][b][j] for i in s) for b in (a, 'fresh'))
                print(f'{lang:5} {nm}, kept: {a:9} {x:4} against {y:3} ratio {f(s):5.2f} [{q[100]:.2f}, {q[3899]:.2f}] | draws to the first find, practice charged: {4000 + N / max(1, x):.0f} against {N / max(1, y):.0f}')
