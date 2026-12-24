"""World for the test 'which part of its experience should a system carry over?' (24 December). No learner here. python experiments/maps/kinds.py LANGUAGE KIND writes a part, then LANGUAGE merge writes scratch/maps/kinds_LANGUAGE.npz and prints the counts.
A kind of rule = how many exits the removable cells have (1, 2, 3, 4) x what must stay the same between the remaining cells: sum (shortest way), max (way whose worst step is smallest), min (way whose narrowest step is widest). With 1 exit all three coincide: ten kinds.
A rule = condition (sign, number) + 1 to 3 actions; action = join all pairs of neighbours with a new length, cut the i-th exit, or drop the cell; new length = a, b, 0, 1 or one operation on two of these. Small enough to try EVERY rule, so chances of success are exact. Actions after 'drop' do nothing.
Languages: full (= < >), wide (= 'at most' 'at least'), equal (=)."""
import sys, os, random, heapq, itertools, numpy as np
LEAF, OP = 'ab01', ('+', '-', '*', 'max', 'min'); SIGN = {'full': '=<>', 'wide': '=[]', 'equal': '='}
F = {'+': lambda x, y: x + y, '-': lambda x, y: x - y, '*': lambda x, y: x * y, 'max': max, 'min': min}
EXPR = [(l,) for l in LEAF] + [(o, x, y) for o in OP for x in LEAF for y in LEAF]
def val(e, a, b): v = {'a': a, 'b': b, '0': 0, '1': 1}; return v[e[0]] if len(e) == 1 else F[e[0]](v[e[1]], v[e[2]])
KINDS = [(1, 'sum')] + [(d, g) for d in (2, 3, 4) for g in ('sum', 'max', 'min')]
def world(d, s):                                                                      # 8 hubs with many exits, linked to each other, and enough cells with exactly d exits
    r = random.Random(f'{d}/{s}'); H = range(8); G = {h: {} for h in H}
    def link(x, y): G[x][y] = G[y][x] = r.randrange(1, 10)
    for h in H: link(h, (h + 1) % 8); link(h, (h + 3) % 8)
    for c in range(8, 8 + (24, 24, 16, 12)[d - 1]):
        G[c] = {}
        for h in r.sample(H, d): link(c, h)
    for h in H:
        while len(G[h]) < 6: link(h, r.choice([x for x in H if x != h and x not in G[h]]))
    return G
def ways(G, s, g):                                                                    # best value of a way from s to every cell
    sg = -1 if g == 'min' else 1; D, q = {}, [(-1e9 if g == 'min' else 0, s)]
    while q:
        l, c = heapq.heappop(q)
        if c in D: continue
        D[c] = l
        for x, w in G[c].items():
            if x not in D: heapq.heappush(q, (l + w if g == 'sum' else max(l, sg * w), x))
    return D
def run(o, d, pre, G, g):
    G = {c: dict(v) for c, v in G.items()}; better = max if g == 'min' else min
    for c in list(G):
        k = len(G[c])
        if not {'=': k == d, '<': k < d, '>': k > d, '[': k <= d, ']': k >= d}[o]: continue
        for a in pre:
            N = sorted(G[c])
            if a[0] == 'cut':
                if a[1] < len(N): del G[c][N[a[1]]], G[N[a[1]]][c]
            else:
                for x, y in itertools.combinations(N, 2):
                    w = val(a[1], G[c][x], G[c][y])
                    if w < 0: return None
                    w = min(w, 10 ** 6)                                                # without a cap a x b grows without limit; real lengths stay below 1,000
                    G[x][y] = G[y][x] = better(w, G[x][y]) if y in G[x] else w
        for x in G[c]: del G[x][c]
        del G[c]
    return G
def solves(o, d, pre, W, g):
    gone = 0
    for G, D in W:
        R = run(o, d, pre, G, g)
        if not R or len(R) < max(4, len(G) / 5): return False
        gone += 1 - len(R) / len(G)
        for c in R:
            E = ways(R, c, g)
            if any(E.get(x) != D[c][x] for x in R if x != c): return False
    return gone / len(W) >= .2
def maps(d, g, S): W = [world(d, s) for s in S]; return [(G, {c: ways(G, c, g) for c in G}) for G in W]
if __name__ == '__main__':
    import pickle
    lang = sys.argv[1]; os.makedirs('scratch/maps', exist_ok=True); part = lambda k: f'scratch/maps/part_{lang}_{k}.pkl'
    if sys.argv[2] != 'merge':
        sig = {}                                                                      # expressions that always give the same number are tried once
        for i, e in enumerate(EXPR): sig.setdefault(tuple(val(e, a, b) for a in range(1, 25) for b in range(1, 25)), []).append(i)
        same = {v[0]: v for v in sig.values()}; act = [('join', EXPR[i], i) for i in same] + [('cut', i, 84 + i) for i in range(4)]
        pres = [()] + [(x,) for x in act] + [(x, y) for x in act for y in act]; k = int(sys.argv[2]); d, g = KINDS[k]; W, V = maps(d, g, range(3)), maps(d, g, range(100, 106)); n = bad = 0; rows = []; keys = set()
        for o in SIGN[lang]:
            for c in range(5):
                for p in pres:
                    if solves(o, c, p, W, g):
                        n += 1
                        if not solves(o, c, p, V, g): bad += 1; continue              # must also hold on six further maps
                        keys.add((o, c, tuple(x[2] for x in p)))
                        for spell in itertools.product(*[same.get(x[2], [x[2]]) for x in p]):
                            for m in range(len(p) + 1, 4): rows.append((k, SIGN[lang].index(o), c, m, len(p), *(list(spell) + [-1, -1])[:2]))
        pickle.dump((rows, keys, n, bad), open(part(k), 'wb')); sys.exit()
    T = [pickle.load(open(part(k), 'rb')) for k in range(10)]; R = np.array(sum((t[0] for t in T), [])); np.savez(f'scratch/maps/kinds_{lang}.npz', rows=R)
    act_p = lambda e: 1 / 3 * (1 / 4 if e >= 84 else .5 / 4 if e < 4 else .5 / 80)
    P = np.array([1 / len(SIGN[lang]) / 5 / 3 * np.prod([act_p(e) for e in r[5:5 + r[4]]]) / 3 for r in R]); print(f'== {lang}: distinct rules that work, per kind', [len(t[1]) for t in T], '| held on the first three maps but not on six more', [t[3] for t in T], '| spelled rules', len(R))
    print('one blind draw in how many works:', [round(1 / P[R[:, 0] == k].sum()) for k in range(10)])
    print('share of the rules for the row kind that also work for the column kind (percent):')
    for a in T: print('  ', *(f'{100 * len(a[1] & b[1]) / max(1, len(a[1])):4.0f}' for b in T))
    A = maps(3, 'sum', range(3)); print('controls: wrong rules accepted', sum([solves('=', 3, (('join', ('+', 'a', '1')),), A, 'sum'), solves('=', 3, (), A, 'sum'), solves('=', 3, (('join', ('max', 'a', 'b')),), A, 'sum')]), 'of 3, right rule accepted', solves('=', 3, (('join', ('+', 'a', 'b')),), A, 'sum'))
