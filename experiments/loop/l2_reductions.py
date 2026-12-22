"""L2. Room for LEARNED changes of representation, counted on the physics list. Which kinds of reduction apply how often, what does each save alone (bits, contents order), and after how many solved formulas has a learner met each kind?
Kinds: P one variable enters as a power law; J a joint rescaling of two or more variables that is not already P; D two variables enter only through sum or difference; all three = the textbook set.
Forecast: P applies in over 70% of the 120 formulas (.85); J saves most bits per use (.5); every kind is met within the first 5 formulas in over 90% of orders (.6). If so, this knowledge is acquired almost at once and then the curve is flat: a loop on ONE world cannot show progress for long, it needs changes of world."""
import sys; sys.argv = ['x']; sys.path.insert(0, 'experiments/x17'); from gate_a import *
out = []; say = lambda s: (out.append(s), print(s, flush=True)); r = np.random.default_rng(1)
def one(t, i): V = vars_(t); x = {v: r.uniform(.3, 2.2, 6) for v in V}; y = dict(x); y[i] = x[i] * 1.7; q = ev(t, y) / ev(t, x); return np.allclose(q, q[0], rtol=1e-8)
def P(t):
    n = 0
    for i in sorted(vars_(t)):
        if i in vars_(t) and one(t, i): t = sub(t, i, 1); n += 1
    return M(1., t[2]), n
def D(t):
    n = 0
    while True:
        V = sorted(vars_(t)); h = next(((i, j) for i, j in itertools.combinations(V, 2) for s in (1, -1) if shifted(t, i, j, s, V, r)), None)
        if h is None: return M(1., t[2]), n
        for a in h:
            try: t = sub(t, a, 0); n += 1; break
            except ZeroDivisionError: pass
        else: return M(1., t[2]), n
def J(t):  # joint rescalings only, single power laws kept
    keep = [i for i in vars_(t) if one(t, i)]; c = t
    for i in keep: c = sub(c, i, 1)
    V = sorted(vars_(c)); 
    if not V: return M(1., t[2]), 0
    fr = min(rank_free(scalings(c), V), key=lambda f: (-len(f), sorted(f)))
    for i in fr: t = sub(t, i, 1)
    return M(1., t[2]), len(fr)
F = [M(1., conv(e, C)[2]) for _, e, C in load()]; ver = {'as given': [(t, 0) for t in F], 'P': [P(t) for t in F], 'J': [J(t) for t in F], 'D': [D(t) for t in F], 'P, then J': [J(P(t)[0]) for t in F], 'all': [(M(1., reduce(t, r)[2]), 1) for t in F]}
for k in (6, 7, 8): KS.append(k); kI[k] = k - 1
for m in (5, 6, 7): [(SH.append((m, c)), sI.__setitem__((m, c), len(SH) - 1)) for c in (0, 1)]
q = .5 ** np.array(KS, float); B0['K'] = q / q.sum(); q = np.array([.5 ** (m + c) for m, c in SH]); B0['S'] = q / q.sum(); bits = {}
for nm, L in ver.items():
    ix = [i for i, (t, _) in enumerate(L) if vars_(t)]; b = Bank(); tr = [eval(rename(strip(L[i][0])), {}) for i in ix]; T = Table(b, tr, [0] * len(ix)); E = [events(b, t)[0] for t in tr]; v = np.zeros(len(L))
    for a, i in enumerate(ix): v[i] = -T.logp(flat(contents(sum((e for j, e in enumerate(E) if j != a), []))), len(vars_(L[i][0])))[a] / math.log(2)
    bits[nm] = v
for nm, L in ver.items():
    u = np.array([n > 0 for _, n in L]); s = bits['as given'] - bits[nm]; say(f'{nm:10s} applies in {u.mean():.0%} of 120; bits left {bits[nm].mean():.1f}; saves {s.mean():.1f} on average' + (f', {s[u].mean():.1f} where it applies' if nm != 'as given' else ''))
A = np.array([[n > 0 for _, n in ver[k]] for k in ('P', 'J', 'D')]).T; first = np.array([[np.argmax(A[o][:, k]) + 1 for k in range(3)] for o in (r.permutation(120) for _ in range(4000))]); say('formulas solved until a kind has been met, median / 95%: ' + ', '.join(f'{k} {np.median(first[:, i]):.0f} / {np.quantile(first[:, i], .95):.0f}' for i, k in enumerate('PJD')) + f'; all three met within five formulas in {np.mean(first.max(1) <= 5):.0%} of orders')
open('results/LOOP/l2.txt', 'w').write('\n'.join(out) + '\n')
