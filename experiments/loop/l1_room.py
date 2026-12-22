"""L1. Is there room for experience in the two-operation world? A count, no learner is built.
PROBLEM. Given: two fully visible operation tables on N opaque names (which operation comes first, argument order and names are shuffled per domain), and a layered network with values on its edges. Wanted: one operation combined over all paths of the other operation along the path. Direct evaluation costs (width^layers x layers) look-ups. A checked licence (associative combiner, plus one-sided distributivity of 'along' over 'combine') allows a layer-by-layer program. PAID FOR: every table look-up, in checking laws as in computing. SOLVED: a licence confirmed on all substitutions.
A learner tests candidate laws (all equations between terms with at most 2 and 3 operations over 3 variables, up to renaming variables) one after another: a false law is dropped at its first counterexample (random substitutions), a true one costs all its substitutions.
ARMS by order of candidates: size; frequency in the other families; links (frequency given the laws already settled here, naive Bayes) ; perfect. Leave one FAMILY out; a family is a set of domains with the same true laws up to swapping operations and arguments.
FORECAST: blind size order costs over 3 times the perfect order (.8). Frequencies close over 80% of that gap (.8). So room for links beyond frequencies is under 40% and this world FAILS my recorded bar (.8). Confirming the true licence is over half of the perfect bill (.9).
STOP: if the gap frequencies -> perfect is under 40%, the world is not used for the loop."""
import sys, itertools, random, numpy as np; sys.path.insert(0, 'experiments/loop'); import domains as d
HELD = {'time', 'games', 'geometry', 'records', 'text', 'symmetry', 'clock', 'linear algebra'}; rnd = np.random.default_rng(8); out = []; say = lambda s: (out.append(s), print(s, flush=True))
def terms(k): return ['x', 'y', 'z'] if k == 0 else [(o, a, b) for i in range(k) for a in terms(i) for b in terms(k - 1 - i) for o in (0, 1)]
def ren(t, m): return m[t] if isinstance(t, str) else (t[0], ren(t[1], m), ren(t[2], m))
def vs(t): return {t} if isinstance(t, str) else vs(t[1]) | vs(t[2])
def ev(t, T, v): return v[t] if isinstance(t, str) else T[t[0]][ev(t[1], T, v), ev(t[2], T, v)]
def nops(t): return 0 if isinstance(t, str) else 1 + nops(t[1]) + nops(t[2])
P = [dict(zip('xyz', p)) for p in itertools.permutations('xyz')]
def canon(l, r): return min(str(sorted([str(ren(l, m)), str(ren(r, m))])) for m in P)
seen = {}
for i in range(3):
    for j in range(i, 4):
        if i + j > 5 or (i == 2 and j == 2) and False: continue
        for l in terms(i):
            if i == 2 and j == 3 and not (l[0] == 0 or l[0] == 1): continue
            for q in terms(j):
                if l == q or (j == 3 and (vs(q) != vs(l) or len(vs(l)) < 3)): continue
                c = canon(l, q)
                if c not in seen: seen[c] = (l, q)
L = sorted(seen.values(), key=lambda e: (nops(e[0]) + nops(e[1]), str(e))); say(f'candidate laws: {len(L)}')
def dual(t, sw, fl): return t if isinstance(t, str) else (lambda o, a, b: (o, b, a) if fl[o] else (o, a, b))(t[0] ^ sw, dual(t[1], sw, fl), dual(t[2], sw, fl))
idx = {canon(*e): i for i, e in enumerate(L)}; nm = [n for n, (f, _) in d.D.items() if f not in HELD]; TR, RC = {}, {}
for n in nm:
    A, B = d.tables(n); N = len(A); T = [A, B]; q = rnd.integers(0, N, (3, 400)); v = dict(zip('xyz', q)); tr = np.zeros(len(L), bool); rc = np.zeros(len(L))
    for i, (l, r_) in enumerate(L):
        a, b = np.broadcast_to(ev(l, T, v), 400), np.broadcast_to(ev(r_, T, v), 400); w = np.flatnonzero(a != b); k = nops(l) + nops(r_); V = sorted(vs(l) | vs(r_))
        if len(w): rc[i] = (w[0] + 1) * k; continue
        g = np.meshgrid(*[np.arange(N)] * len(V), indexing='ij'); u = dict(zip(V, g)); u = {c: u.get(c, g[0]) for c in 'xyz'}; bad = np.flatnonzero((np.asarray(ev(l, T, u)) != np.asarray(ev(r_, T, u))).ravel()); tr[i] = not len(bad); rc[i] = N ** len(V) * k if tr[i] else (400 + N ** len(V) / (len(bad) + 1)) * k
    TR[n], RC[n] = tr, rc
def lic(o): c, a = o, 1 - o; return [((c, (c, 'x', 'y'), 'z'), (c, 'x', (c, 'y', 'z'))), ((a, 'x', (c, 'y', 'z')), (c, (a, 'x', 'y'), (a, 'x', 'z'))), ((a, (c, 'x', 'y'), 'z'), (c, (a, 'x', 'z'), (a, 'y', 'z')))]
LI = [[idx[canon(*e)] for e in lic(o)] for o in (0, 1)]
def image(i, s): return idx.get(canon(dual(L[i][0], s[0], s[1:]), dual(L[i][1], s[0], s[1:])))
SY = list(itertools.product((0, 1), repeat=3)); IM = {s: np.array([image(i, s) for i in range(len(L))]) for s in SY}; sig = {n: min(tuple(np.sort(IM[s][TR[n]])) for s in SY) for n in nm}; fam = {}
for n in nm: fam.setdefault(sig[n], []).append(n)
say(f'{len(nm)} development domains form {len(fam)} families: ' + ' || '.join(f'{len(k)} laws: ' + '; '.join(v) for k, v in fam.items()))
def done(n, S):  # combiner o associative and one distributivity settled as true
    return any(LI[o][0] in S and (LI[o][1] in S or LI[o][2] in S) for o in (0, 1))
def run(n, score):  # score: None or function(settled) -> priority; laws tested in order until a licence is complete
    S, c, conf, left = set(), 0., 0., np.arange(len(L)); 
    if callable(score):
        lp = score[0]
    order = score if not callable(score) else None
    for i in order:
        c += RC[n][i]
        if TR[n][i]: S.add(i); conf += RC[n][i]
        if done(n, S): return c, conf
    return None
def linked(n, others, W):  # naive Bayes over orientations and past domains: posterior on (domain, orientation) given settled laws
    H = [(TR[m][IM[s]], w * .125) for m, w in zip(others, W) for s in SY]; M = np.array([h[0] for h in H]); p = np.log(np.array([h[1] for h in H])); S, c, dn = set(), 0., np.zeros(len(L), bool); use = {i for l in LI for i in l}
    while True:
        q = np.exp(p - p.max()); q /= q.sum(); pr = q @ (M * .98 + .01); pr[dn] = -1; need = np.array(sorted(use - set(np.flatnonzero(dn)))); 
        if len(need) == 0: return None
        i = need[np.argmax(pr[need])]; dn[i] = True; c += RC[n][i]; p += np.log(np.where(M[:, i], .98, .02) if TR[n][i] else np.where(M[:, i], .02, .98))
        if TR[n][i]: S.add(i)
        if done(n, S): return c
res = []
for k, v in fam.items():
    oth = [m for m in nm if m not in v]; W = [1 / len(fam[sig[m]]) for m in oth]; fr = sum(w * TR[m][IM[s]] for m, w in zip(oth, W) for s in SY)
    for n in v:
        if not any(TR[n][l[0]] and (TR[n][l[1]] or TR[n][l[2]]) for l in LI): say(f'   no licence exists: {n}'); continue
        a = run(n, np.arange(len(L))); tie = rnd.random(len(L)) * 1e-9; b = run(n, np.argsort(-(fr + tie), kind='stable')); use = sorted({i for l in LI for i in l}); c = run(n, sorted(use, key=lambda i: -fr[i] + tie[i])); e = linked(n, oth, W); best = min(sum(RC[n][i] for i in q) for l in LI for q in ([l[0], l[1]], [l[0], l[2]]) if all(TR[n][i] for i in q)); res.append((k, a[0], b[0], c[0], e, best)); say(f'   {n}: size {a[0]:,.0f}; frequency, all laws {b[0]:,.0f}; frequency, the six licence laws {c[0]:,.0f}; links {e:,.0f}; perfect {best:,.0f}')
F = {}; [F.setdefault(x[0], []).append(np.array(x[1:]) / x[-1]) for x in res]; g = np.array([np.exp(np.mean(np.log(np.array(v)), 0)) for v in F.values()]); m = np.exp(np.log(g).mean(0)); say(f'families weighted equally ({len(g)}), bill relative to perfect (geometric mean): size {m[0]:.2f}, frequency over all laws {m[1]:.2f}, frequency over licence laws {m[2]:.2f}, links {m[3]:.2f}, perfect 1'); say(f'room left after the frequency order that knows what a licence is: {1 - 1 / m[2]:.0%} of its bill (bar: 40%)')
open('results/LOOP/l1.txt', 'w').write('\n'.join(out) + '\n')
