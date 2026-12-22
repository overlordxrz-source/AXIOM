"""X17 gate A. At which place would each formula come up in a learner's order of tries, before it searches? Counting only.
usage: gate_a.py pool SEED N           sample candidates (saved outside git)
       gate_a.py run {pos|neg|nat} DRAWS     controls (made-up lists) or the natural list
       gate_a.py seq ORDERS                  natural list as a sequence, cumulative bills
Definitions and forecasts: research/preregistrations/X17_GATE_A.md"""
import sys, glob, pickle, math, os; sys.path.insert(0, 'experiments/x17'); from formulas import *; from collections import Counter, defaultdict; import scipy.sparse as sp
SCR = os.environ.get('X17_SCRATCH', '/private/tmp/claude-501/s/973041216138/scratchpad/x17'); os.makedirs(SCR, exist_ok=True)
TY = ['v', 'S', 'sin', 'cos', 'exp', 'log', 'tanh', 'tan', 'asin', 'acos']; PO = ['1', '-1', '2', '-2', '1/2', '-1/2', '3', '-3', '3/2', '-3/2', '4', '-4', '5', '-5', '6', '-6']; TPs = [(t, p) for t in TY for p in PO]
bT = np.array([.5, 1 / 6] + [1 / 24] * 8); bP = .5 ** np.arange(1, len(PO) + 1); bP /= bP.sum(); KS = [1, 2, 3, 4, 5]; bK = .5 ** np.arange(1, 6); bK /= bK.sum(); SH = [(m, c) for m in (1, 2, 3, 4) for c in (0, 1) if m + c >= 2]; bS = np.array([.5 ** (m + c) for m, c in SH]); bS /= bS.sum(); kI, sI, tI = ({v: i for i, v in enumerate(L)} for L in (KS, SH, TPs)); B0 = dict(K=bK, T=np.outer(bT, bP).ravel(), S=bS)
def typ(a): return a[0] if a[0] in 'vS' else a[1]
class Bank:  # unique non-variable factors, each with its own inner events; evaluation bottom-up by depth
    def __init__(s): s.id, s.f, s.ev, s.ch, s.dep, s.core, s.hol, s.ctx = {}, [], [], [], [], [], [], []; s.roots, s.E, s.C = {}, {}, {}
    def prod(s, m, ctx):   # events of a product in context ctx; m = ('M', ((atom, power), ...))
        e, ch, d = [], [], 0; fs = m[1]; e.append(('K', ctx, len(fs), 1)); c = math.lgamma(len(fs) + 1) - sum(math.lgamma(k + 1) for k in Counter(map(repr, fs)).values()); nv = 0
        for a, p in fs:
            e.append(('T', ctx, (typ(a), p), 1))
            if a[0] == 'v': nv += 1
            else: i = s.factor(a, p); ch.append(i); d = max(d, s.dep[i])
        return e, ch, c, nv, d
    def factor(s, a, p):
        k = repr((a, p))
        if k in s.id: return s.id[k]
        ctx = (typ(a), p); E, CH, c, nv, d = [], [], 0., 0, 0; hol = [0, 0., []]
        ms = [a[2]] if a[0] == 'F' else [m for m in a[1] if m[1]]
        if a[0] == 'S': E.append(('S', ctx, (len(ms), int(len(ms) < len(a[1]))), 1)); c += math.lgamma(len(ms) + 1) - sum(math.lgamma(k + 1) for k in Counter(map(repr, ms)).values())
        for m in ms:
            e, ch, c1, n1, d1 = s.prod(m, ctx); E += e; CH += ch; c += c1; nv += n1; d = max(d, d1)
            v = [p_ for b, p_ in m[1] if b[0] == 'v']; hol[0] += len(v); hol[2] += [('PV', q) for q in v] + ([('KV', len(v))] if v else [])
        for j in CH: hol[0] += s.hol[j][0]; hol[2] += s.hol[j][1]
        i = len(s.f); s.id[k] = i; s.f.append((a, p)); s.ev.append((E, c, nv)); s.ch.append(CH); s.dep.append(d + 1); s.core.append(repr((core(a, False), p))); s.hol.append((hol[0], hol[2])); s.ctx.append(ctx); return i
    def root(s, m): e, ch, c, nv, d = s.prod(m, 'root'); return e, ch, c, nv
class Table:  # matrix form of a list of trees
    def __init__(s, bank, trees, nvars):
        s.b, s.n = bank, np.array(nvars); s.R = [bank.root(t) for t in trees]; s.ix = {}; F = len(bank.f)
        def mat(L, n): r = [(i, s.ix.setdefault(x[:3], len(s.ix)), x[3]) for i, l in enumerate(L) for x in l]; return r, n
        fe, _ = mat([e[0] for e in bank.ev], F); re_, _ = mat([r[0] for r in s.R], len(trees)); D = len(s.ix); cs = lambda t, n, m: sp.csr_matrix(([x[2] for x in t], ([x[0] for x in t], [x[1] for x in t])), (n, m), dtype=float)
        s.FE, s.RE = cs(fe, F, D), cs(re_, len(trees), D); s.FC = cs([(i, j, 1) for i, c in enumerate(bank.ch) for j in c], F, F); s.RC = cs([(i, j, 1) for i, r in enumerate(s.R) for j in r[1]], len(trees), F)
        s.fc, s.fv, s.rc, s.rv = np.array([e[1] for e in bank.ev]), np.array([e[2] for e in bank.ev]), np.array([r[2] for r in s.R]), np.array([r[3] for r in s.R]); s.dep = np.array(bank.dep); s.lv = [np.flatnonzero(s.dep == d) for d in range(1, s.dep.max() + 1)]; s.sub = [(l, s.FE[l], s.FC[l]) for l in s.lv]
        s.keys = list(s.ix); g = defaultdict(list); [g[k[0]].append(j) for j, k in enumerate(s.keys)]; s.g = {}
        for kd, js in g.items(): I = dict(K=kI, T=tI, S=sI)[kd]; cx = {}; s.g[kd] = (np.array(js), np.array([I[s.keys[j][2]] for j in js]), np.array([cx.setdefault(s.keys[j][1], len(cx)) for j in js]), cx)
        s.core, s.HV = np.array(bank.core), np.array([h[0] for h in bank.hol])
    def logp(s, th, n, parts=None):  # th: event kind -> array [context, value] of probabilities
        l = np.zeros(len(s.keys)); 
        for kd, (js, vi, ci, cx) in s.g.items(): l[js] = np.log(th[kd](cx)[ci, vi])
        P = np.zeros(len(s.b.f)); ln = math.log(n)
        for d, (r_, e, c) in enumerate(s.sub):
            P[r_] = e @ l + c @ P + s.fc[r_] - s.fv[r_] * ln
            if parts is not None: phi, w, H, T1 = parts; q = w[r_] > 0; k = r_[q]; P[k] = np.logaddexp(math.log1p(-phi) + P[k], math.log(phi) + np.log(w[k]) + H[k] - s.HV[k] * ln - T1[k]); P[r_[~q]] += math.log1p(-phi)
        return s.RE @ l + s.RC @ P + s.rc - s.rv * ln
def events(bank, tree):  # all events of one formula, with context
    e, ch, *_ = bank.root(tree); E = list(e); st = list(ch); fs = []
    while st: i = st.pop(); fs.append(i); E += bank.ev[i][0]; st += bank.ch[i]
    return E, fs
IDX = dict(K=kI, T=tI, S=sI); GRID = (.5, 1, 2, 4, 8, 16, 32, 64)
def contents(E):  # frequencies, mildly smoothed towards the uniform grammar; powers also borrow from the general frequency of powers. smoothing strength by likelihood
    out = {}
    for kd, b in B0.items():
        c = np.zeros(len(b)); [c.__setitem__(IDX[kd][v], c[IDX[kd][v]] + k) for q, _, v, k in E if q == kd]
        if kd == 'T': C = c.reshape(len(TY), -1); t = (C.sum(1) + 2 * bT) / (C.sum() + 2); p = (C.sum(0) + 2 * bP) / (C.sum() + 2); b = np.outer(t, p).ravel()
        a = max(GRID, key=lambda a: dm(c, a * b)); out[kd] = (c + a * b) / (c.sum() + a)
    return out
from scipy.special import gammaln
def dm(c, ab): return gammaln(ab.sum()) - gammaln(ab.sum() + c.sum()) + (gammaln(ab + c) - gammaln(ab)).sum()
def par(x): return x if x == 'root' else x[0]
def links(E, base, extra=None):  # frequencies given the enclosing thing: first its kind, then kind and power; strength by likelihood
    out = {}
    for kd, b in base.items():
        A, B = defaultdict(lambda: np.zeros(len(b))), defaultdict(lambda: np.zeros(len(b)))
        for q, cx, v, k in E:
            if q == kd: A[par(cx)][IDX[kd][v]] += k; B[cx][IDX[kd][v]] += k
        a1 = max(GRID, key=lambda a: sum(dm(c, a * b) for c in A.values())); t1 = {x: (c + a1 * b) / (c.sum() + a1) for x, c in A.items()}
        a2 = max(GRID, key=lambda a: sum(dm(c, a * t1[par(x)]) for x, c in B.items())); out[kd] = (lambda cx, t1=t1, B=B, a2=a2, b=b: np.array([(B[x] + a2 * t1.get(par(x), b)) / (B[x].sum() + a2) if x in B else t1.get(par(x), b) for x in cx]))
    return out
flat = lambda th: {k: (lambda cx, v=v: np.tile(v, (len(cx), 1))) for k, v in th.items()}
def redeal(E, r):
    o = []
    for kd in B0: L = [x for x in E if x[0] == kd]; q = r.permutation(len(L)); o += [(kd, L[j][1], x[2], x[3]) for j, x in zip(q, L)]
    return o
def gen(th, n, r, depth=0, ctx='root'):  # draw one tree (numbers random) from a model
    k = KS[r.choice(len(KS), p=th['K']([ctx])[0])]; fs = []
    for _ in range(k):
        t, p = TPs[r.choice(len(TPs), p=th['T']([ctx])[0])]; q = Q(p); c2 = (t, p)
        if t != 'v' and depth > 3: return None
        if t == 'v': fs.append((('v', int(r.integers(n))), q)); continue
        if t == 'S':
            m, c = SH[r.choice(len(SH), p=th['S']([c2])[0])]; ts = [gen(th, n, r, depth + 1, c2) for _ in range(m)]
            if None in ts: return None
            fs.append((('S', tuple(ts) + ((M(float(r.uniform(.5, 2)), ()),) if c else ())), q))
        else:
            a = gen(th, n, r, depth + 1, c2)
            if a is None: return None
            fs.append((('F', t, a), q))
    return ('M', float(r.uniform(.5, 2)), tuple(fs))
def redo(t): # bring a raw tree to the common form
    r = M(t[1], ())
    for a, p in t[2]:
        if a[0] == 'v': f = M(1., ((a, Q(1)),))
        elif a[0] == 'S': f = add([redo(m) for m in a[1]])
        else: f = fun(a[1], redo(a[2]))
        r = mul(r, pw(f, p))
    return r
def sraw(t): return t if t[0] == 'v' else ('M', tuple(sorted(((sraw(a), str(p)) for a, p in t[2]), key=repr))) if t[0] == 'M' else ('S', tuple(sorted((sraw(m) for m in t[1]), key=repr))) if t[0] == 'S' else ('F', t[1], sraw(t[2]))
def ok(t, n, r):  # a legal candidate: in common form, uses all n variables, nothing left that the standard tests would strip
    try:
        s = sraw(t)
        if vars_(t) != set(range(n)) or all(a[0] == 'v' for a, _ in t[2]) or strip(redo(t)) != s: return None
        if rank_free(scalings(t), list(range(n))) != {frozenset()}: return None
        if any(shifted(t, i, j, sg, list(range(n)), r) for i, j in itertools.combinations(range(n), 2) for sg in (1, -1)): return None
        return s
    except (ZeroDivisionError, OverflowError, ValueError, AssertionError): return None
def natural():
    r = np.random.default_rng(1); out = []
    for nm, e, C in load():
        u = reduce(conv(e, C), r); V = sorted(vars_(u)); 
        if V: out.append((nm, eval(rename(strip(u)), {}), len(V), u))
    return out
LISTS = {}
def the_list(kind):
    if kind not in LISTS: LISTS[kind] = natural() if kind == 'nat' else made_up(kind, np.random.default_rng(77))
    return LISTS[kind]
def models_for_pool(kind):
    N = the_list(kind); b = Bank(); E = sum((events(b, t)[0] for _, t, _, _ in N), []); c = contents(E); u = {k: (.5 * B0[k] + .5 * c[k]) for k in B0}; return dict(none=flat(B0), contents=flat(c), links=links(E, c), mid=flat(u))
def pool(kind, seed, N):
    r = np.random.default_rng(seed); mo = models_for_pool(kind); out = {1: [], 2: []}; tr = {1: 0, 2: 0}; nm = list(mo)
    for n in (1, 2):
        for i in range(N if n == 2 else N // 2):
            tr[n] += 1; t = gen(mo[nm[i % 4]], n, r)
            if t is not None:
                s = ok(t, n, r)
                if s: out[n].append(s)
    pickle.dump((out, tr), open(f'{SCR}/pool_{kind}_{seed}.pkl', 'wb')); print(seed, {n: (len(v), tr[n]) for n, v in out.items()}, flush=True)
def outcome(u, n):  # what a few extra measurements on the new problem show, per remaining variable: behaviour for small and large values
    res = []
    V = sorted(vars_(u)); assert len(V) == n   # natural formulas keep their own numbering (first run crashed here, nothing scored)
    for i in V:
        y = {j: np.ones(2) for j in V}; q = []
        for lo, hi in ((1e-4, 1e-3), (30., 33.)):
            y[i] = np.array([lo, hi]); f = np.abs(ev(u, y)); s = np.log(f[1] / f[0]) / math.log(hi / lo) if np.all(np.isfinite(f)) and f.min() > 0 else 99.; q.append(str(round(2 * s) / 2) if abs(2 * s - round(2 * s)) < .15 and abs(s) < 6 else 'other')
        res.append(tuple(q))
    return res
def tests(u, n): o = outcome(u, n); return ('-', tuple(sorted(x[0] for x in o)), tuple(sorted(x[1] for x in o)), tuple(sorted(o)))
class World:
    def __init__(s, kind, half=None):  # items: (name, tree, n, numeric tree)
        items = the_list(kind)
        s.items = [x for x in items if x[2] in (1, 2)]; s.dropped = len(items) - len(s.items); s.b = Bank(); P = [pickle.load(open(f, 'rb')) for f in sorted(glob.glob(f'{SCR}/pool_{kind}_*.pkl'))]; P = P if half is None else P[half::2]; s.T = {}; mo = models_for_pool(kind); r = np.random.default_rng(4); th = flat(contents(sum((events(s.b, x[1])[0] for x in items), []))); s.rand = []
        while len(s.rand) < 300:  # made-up parts for the control: same frequencies, no origin in experience
            t = gen(th, 1, r); q = ok(t, 1, r) if t is not None else None
            if q: s.rand.append(events(s.b, q)[1])
        for n in (1, 2):
            tr = [t for o, _ in P for t in o[n]]; its = [k for k, x in enumerate(s.items) if x[2] == n]; U = {}; cnt = Counter(map(repr, tr)); [U.setdefault(repr(t), t) for t in tr]; ks = list(U); s.T[n] = [ks, [U[k] for k in ks], np.array([cnt[k] for k in ks], float), sum(t[n] for _, t in P), its]
        for n in (1, 2): [s.b.root(t) for t in s.T[n][1]]
        for x in s.items: s.b.root(x[1])
        for n in (1, 2): ks, tr, c, N, its = s.T[n]; t = Table(s.b, tr + [s.items[k][1] for k in its], [n] * (len(tr) + len(its))); lq = np.logaddexp.reduce([t.logp(m, n) for m in mo.values()], 0)[:len(tr)] - math.log(4); s.T[n] = (t, c / N / np.exp(lq), {k: len(tr) + j for j, k in enumerate(its)}, len(tr), None)
        s.ev = [events(s.b, x[1]) for x in s.items]; s.core = [repr(core(x[1])) for x in s.items]; s.test = [tests(x[3], x[2]) for x in s.items]; s.form = [repr(x[1]) for x in s.items]
    def place(s, k, th, parts=None, store=None):
        n = s.items[k][2]; t, w, pos, m, _ = s.T[n]; lp = t.logp(th, n, parts); 
        if store is not None: rho, forms = store; lp = lp + math.log1p(-rho); q = forms.get(s.form[k], 0.); lp[pos[k]] = np.logaddexp(lp[pos[k]], math.log(rho * q)) if q else lp[pos[k]]
        a = lp[pos[k]]; d = lp[:m] - a; return 1 + w[d > 1e-9].sum() + .5 * w[np.abs(d) <= 1e-9].sum(), -a / math.log(2)
def parts_of(W, E, exp, c, base=None):  # stored parts with holes: share by leave-one-out likelihood on experience
    b = W.b; cn = Counter(x for k in (exp if base is None else range(len(base))) for x in {b.core[i] for i in (W.ev[k][1] if base is None else base[k])}); tot = sum(cn.values())
    if not tot: return None
    w = np.array([cn.get(x, 0) / tot for x in b.core]); T = c['T'].reshape(len(TY), -1); pv = T[0] / T[0].sum(); kv = c['K']; H = np.array([sum(math.log(pv[PO.index(v)]) if q == 'PV' else math.log(kv[kI[v]]) for q, v in h[1]) for h in b.hol]); T1 = np.array([math.log(c['T'][tI[x]]) for x in b.ctx]); return w, H, T1, cn, tot
def pick_phi(W, exp, cn, tot):  # how often a factor of one experienced formula had been seen in another one
    s = n = 0
    for k in exp:
        for i in W.ev[k][1]: n += 1; s += cn[W.b.core[i]] > 1
    return min(.9, max(.05, (s + 1) / (n + 2)))
def arms(W, k, exp, r, which=None):
    E = sum((W.ev[j][0] for j in exp), []); c = contents(E); out = {}; F = flat(c); out['none'] = W.place(k, flat(B0)); out['contents'] = W.place(k, F); out['links'] = W.place(k, links(E, c)); out['re-dealt links'] = W.place(k, links(redeal(E, r), c))
    pt = parts_of(W, E, exp, c)
    if pt: phi = pick_phi(W, exp, pt[3], pt[4]); out['parts'] = W.place(k, F, (phi, *pt[:3]))
    else: out['parts'] = out['contents']
    pk = r.choice(len(W.rand), max(1, len(exp))); pr = parts_of(W, E, exp, c, [W.rand[j] for j in pk]); out['random parts'] = W.place(k, F, (phi if pt else .05, *pr[:3])) if pr else out['contents']
    for nm, te in (('tests', lambda j, q: W.test[j][q]), ('re-dealt tests', None)):
        if te is None: q_ = dict(zip(exp, r.permutation(exp))); te = lambda j, q: W.test[q_[j]][q]
        best = None
        for q in range(4):  # which measurement was informative in the past: by likelihood of the outermost events
            G = defaultdict(list); [G[te(j, q)].extend(x for x in W.ev[j][0] if x[1] == 'root') for j in exp]; sc = {}
            for a in GRID: sc[a] = sum(dm(cnt(g, kd), a * c[kd]) for g in G.values() for kd in ('K', 'T'))
            a = max(sc, key=sc.get)
            if best is None or sc[a] > best[0]: best = (sc[a], q, a, G)
        _, q, a, G = best; g = G.get(W.test[k][q], []); th = dict(F)
        for kd in ('K', 'T'): v = (cnt(g, kd) + a * c[kd]) / (cnt(g, kd).sum() + a); th[kd] = (lambda cx, v=v, b=c[kd]: np.array([v if x == 'root' else b for x in cx]))
        out[nm] = W.place(k, th)
    f = Counter(W.form[j] for j in exp); rho = min(.9, max(.02, (sum(v for v in f.values() if v > 1) + .5) / (len(exp) + 1))); out['store of answers'] = W.place(k, F, None, (rho, {x: v / len(exp) for x, v in f.items()})) if exp else out['contents']
    return out
def cnt(E, kd):
    c = np.zeros(len(B0[kd])); 
    for q, _, v, k in E:
        if q == kd: c[IDX[kd][v]] += k
    return c
def made_up(kind, r):  # lists of 80 made-up formulas; 'pos': what stands inside depends sharply on what is outside; 'neg': no dependence, same frequencies as the natural list
    b = Bank(); N = natural(); E = sum((events(b, t)[0] for _, t, _, _ in N), []); c = contents(E); th = flat(c)
    if kind == 'pos':
        nxt = {}; ty = ['S', 'sin', 'cos', 'exp', 'log', 'tanh']
        for i, t in enumerate(ty): nxt[t] = ty[(i + 1) % 6]
        def T(cx):
            o = []
            for x in cx: v = np.zeros((len(TY), len(PO))); t = None if x == 'root' else nxt.get(x[0]); v[0, :4] = [.3, .06, .12, .02]; v[1:7, 0] = .06; v[1:7, 1] = .02; (v.__setitem__((slice(1, 7), slice(None)), 0), v.__setitem__((TY.index(t), 0), .45)) if t else None; o.append((v / v.sum()).ravel())
            return np.array(o)
        th['T'] = T
    out = []
    while len(out) < 80:
        n = 1 if r.random() < .65 else 2; t = gen(th, n, r); s = ok(t, n, r) if t is not None else None
        if s: out.append((f'{kind}{len(out)}', s, n, t))
    return out
CAP = 1e6
PAIRS = (('none', 'contents'), ('contents', 'links'), ('re-dealt links', 'links'), ('contents', 'parts'), ('random parts', 'parts'), ('contents', 'tests'), ('re-dealt tests', 'tests'), ('contents', 'store of answers'))
def report(res, W, cores, say):
    A = list(res[0][1]); cs = sorted({cores[k] for k, _ in res}); g = {a: np.array([np.mean([min(o[a][0], CAP) for k, o in res if cores[k] == c]) for c in cs]) for a in A}; lg = {a: np.array([np.mean([math.log2(min(o[a][0], CAP)) for k, o in res if cores[k] == c]) for c in cs]) for a in A}; bt = {a: np.array([np.mean([o[a][1] for k, o in res if cores[k] == c]) for c in cs]) for a in A}; r = np.random.default_rng(0); I = r.integers(0, len(cs), (2000, len(cs)))
    say(f'   {len(res)} cases, {len(cs)} structures of equal weight, bill per formula at most {CAP:.0e} tries')
    for a in A: say(f'   {a:18s} total bill {g[a].mean():10,.0f}   typical {2 ** lg[a].mean():8,.0f}   bits {bt[a].mean():5.1f}   beyond the cap {np.mean([o[a][0] >= CAP for _, o in res]):.0%}')
    # amendment of 22 December, after the positive control failed the registered total: bill at equal success
    pl = {a: np.exp(np.array([np.mean([math.log(o[a][0]) for k, o in res if cores[k] == c]) for c in cs])) for a in A}
    def b80(v, q=.8): b = np.sort(v)[int(math.ceil(q * len(v))) - 1]; return np.minimum(v, b).mean()
    say('   bill per structure, failures included, at the smallest equal budget that finds 80% (60%, 90%) of the structures: ' + ', '.join(f'{a} {b80(pl[a]):,.0f} ({b80(pl[a], .6):,.0f}, {b80(pl[a], .9):,.0f})' for a in A))
    for a, b in PAIRS: x = np.array([b80(pl[a][i]) / b80(pl[b][i]) for i in I]); say(f'   EQUAL SUCCESS {a} / {b}: {b80(pl[a]) / b80(pl[b]):.2f} [{np.quantile(x, .025):.2f}, {np.quantile(x, .975):.2f}]')
    for a, b in (('none', 'contents'), ('contents', 'links'), ('re-dealt links', 'links'), ('contents', 'parts'), ('random parts', 'parts'), ('contents', 'tests'), ('re-dealt tests', 'tests'), ('contents', 'store of answers')):
        x = g[a][I].mean(1) / g[b][I].mean(1); y = 2 ** (lg[a] - lg[b])[I].mean(1); say(f'   {a} / {b}: total {g[a].mean() / g[b].mean():.2f} [{np.quantile(x, .025):.2f}, {np.quantile(x, .975):.2f}], typical {2 ** (lg[a] - lg[b]).mean():.2f} [{np.quantile(y, .025):.2f}, {np.quantile(y, .975):.2f}]')
def main(kind, draws, size, seed=0, half=None):
    W = World(kind, half); r = np.random.default_rng(seed); res = {'unfamiliar': [], 'as it comes': []}
    for k in range(len(W.items)):
        for mode in res:
            O = [j for j in range(len(W.items)) if j != k and (mode == 'as it comes' or W.core[j] != W.core[k])]
            for _ in range(draws): res[mode].append((k, arms(W, k, list(r.choice(O, min(size, len(O)), False)), r)))
    return W, res
def hindsight(W, r): return [(k, arms(W, k, list(range(len(W.items))), r)) for k in range(len(W.items))]
def seq(W, orders, say, seed=5):
    r = np.random.default_rng(seed); n = len(W.items); A = None; bill = defaultdict(lambda: np.zeros((orders, n))); new = np.zeros((orders, n), bool)
    for o in range(orders):
        q = list(r.permutation(n))
        for t, k in enumerate(q):
            x = arms(W, k, q[:t], r) if t else {a: W.place(k, flat(B0)) for a in A0}; new[o, t] = W.core[k] not in {W.core[j] for j in q[:t]}
            for a, v in x.items(): bill[a][o, t] = min(v[0], CAP)
    return dict(bill), new
def seq_report(bill, new, say):
    orders, n = new.shape
    say(f'{orders} random orders of all {n} formulas; bill per formula at most {CAP:.0e} tries; plain products cost no search in any arm and are left out')
    c = {a: np.cumsum(b, 1) for a, b in bill.items()}; base = c['none']
    for a, b in bill.items():
        sbs = np.cumsum(np.minimum(np.minimum(2 * b, 2 * bill['none']), CAP), 1); be = [next((t + 1 for t in range(n) if np.all(c[a][o, t:] < base[o, t:])), None) for o in range(orders)]
        say(f'   {a:18s} typical bill by quarter of the sequence, new structures: ' + ' / '.join(f'{2 ** np.mean(np.log2(b[:, u:u + n // 4][new[:, u:u + n // 4]])):6,.0f}' for u in range(0, n - 3, n // 4)) + '; repeated structures: ' + ' / '.join(f'{2 ** np.mean(np.log2(b[:, u:u + n // 4][~new[:, u:u + n // 4]])):5,.0f}' for u in range(0, n - 3, n // 4)) + '; cumulative bill relative to no memory after 10, 20, 40, all: ' + ' / '.join(f'{(c[a][:, t - 1] / base[:, t - 1]).mean():.2f}' for t in (10, 20, 40, n)) + f'; side by side with no memory, all: {(sbs[:, -1] / base[:, -1]).mean():.2f}; stays cheaper from formula (median) {np.median([x or n + 1 for x in be]):.0f}')
A0 = ['none', 'contents', 'links', 're-dealt links', 'parts', 'random parts', 'tests', 're-dealt tests', 'store of answers']
def representation(say):  # bits with names and factors as given, against bits after the standard tests
    for k in (6, 7, 8): KS.append(k); kI[k] = k - 1   # formulas as given have up to 8 factors and longer sums; used only here, after all scores
    for m in (5, 6, 7): [(SH.append((m, c)), sI.__setitem__((m, c), len(SH) - 1)) for c in (0, 1)]
    q = .5 ** np.array(KS, float); B0['K'] = q / q.sum(); q = np.array([.5 ** (m + c) for m, c in SH]); B0['S'] = q / q.sum(); b = Bank(); F = []
    for nm, e, C in load():
        t = conv(e, C); u = reduce(t, np.random.default_rng(1))
        if vars_(u): F.append((eval(rename(strip(M(1., t[2]))), {}), len(vars_(t)), eval(rename(strip(u)), {}), len(vars_(u))))
    T = Table(b, [x[0] for x in F] + [x[2] for x in F], [0] * 2 * len(F)); m = len(F); ev_ = [[events(b, x[j])[0] for x in F] for j in (0, 2)]
    for nm in ('no memory', 'contents, all other formulas'):
        B = [[], []]
        for k, x in enumerate(F):
            for j in (0, 1): th = B0 if nm == 'no memory' else contents(sum((e for i, e in enumerate(ev_[j]) if i != k), [])); B[j].append(-T.logp(flat(th), x[1 + 2 * j])[k + j * m] / math.log(2))
        B = np.array(B); say(f'representation, {nm}: bits to name the formula as given {B[0].mean():.1f}, after the standard tests {B[1].mean():.1f}; saving {(B[0] - B[1]).mean():.1f} bits per formula')
if __name__ == '__main__':
    a = sys.argv; out = []; say = lambda s: (out.append(s), print(s, flush=True))
    if a[1] == 'pool': pool(a[2], int(a[3]), int(a[4]))
    if a[1] == 'run':
        kind, draws, size = a[2], int(a[3]), int(a[4]); sd = int(a[5]) if len(a) > 5 else 0; tag = f'{kind}_{size}' + (f'_s{sd}' if len(a) > 5 else ''); W, res = main(kind, draws, size, sd); say(f'list {kind}: {len(W.items)} formulas (left out: {W.dropped} with 3 variables), {len(set(W.core))} structures; candidates sampled ' + ', '.join(f'{n} variables {W.T[n][3]}' for n in (1, 2)) + f'; experience {size} formulas, {draws} draws')
        res['in hindsight: experience contains the formula itself'] = hindsight(W, np.random.default_rng(3))
        for m, v in res.items(): say(f' {m}:'); report(v, W, W.core, say)
        open(f'results/X17/gateA/run_{tag}.txt', 'w').write('\n'.join(out) + '\n'); pickle.dump({m: [(W.items[k][0], {x: tuple(map(float, y)) for x, y in o.items()}) for k, o in v] for m, v in res.items()}, open(f'results/X17/gateA/run_{tag}.pkl', 'wb'))
    if a[1] == 'report':  # the same report from saved raw counts
        G_ = [pickle.load(open(f, 'rb')) for f in sorted(glob.glob(f'results/X17/gateA/run_{a[2]}_{a[3]}*.pkl'))]; g_ = {m: sum((q[m] for q in (G_ if 'hindsight' not in m else G_[:1])), []) for m in G_[0]}; L = {x[0]: repr(core(x[1])) for x in the_list(a[2])}
        for m, v in g_.items(): say(f' {a[2]}, {m}:'); report([(n, o) for n, o in v], None, L, say)
        open(f'results/X17/gateA/report_{a[2]}_{a[3]}.txt', 'w').write('\n'.join(out) + '\n')
    if a[1] == 'seq': pickle.dump(seq(World('nat'), int(a[2]), say, int(a[3])), open(f'results/X17/gateA/seq_{a[3]}.pkl', 'wb'))
    if a[1] == 'seqreport':
        Z = [pickle.load(open(f, 'rb')) for f in sorted(glob.glob('results/X17/gateA/seq_*.pkl'))]; seq_report({k: np.concatenate([z[0][k] for z in Z]) for k in A0}, np.concatenate([z[1] for z in Z]), say); representation(say); open('results/X17/gateA/sequence.txt', 'w').write('\n'.join(out) + '\n')
    if a[1] == 'half':  # is the count of places stable? two disjoint halves of the sampled candidates
        R = []
        for h in (0, 1): W = World(a[2], h); r = np.random.default_rng(0); R.append([[v[0] for v in arms(W, k, list(np.random.default_rng(k).choice([j for j in range(len(W.items)) if j != k], 50, False)), np.random.default_rng(k)).values()] for k in range(len(W.items))])
        R = np.minimum(np.array(R), CAP); L = np.log2(R[0] / R[1]); say(f'{a[2]}: place from two halves of the sample, |log2 ratio| median {np.median(abs(L)):.2f}, 95% {np.quantile(abs(L), .95):.2f}; mean bill per arm, half 1 / half 2: ' + ', '.join(f'{x} {p:,.0f} / {q:,.0f}' for x, p, q in zip(A0, R[0].mean(0), R[1].mean(0)))); open(f'results/X17/gateA/half_{a[2]}.txt', 'w').write('\n'.join(out) + '\n')
