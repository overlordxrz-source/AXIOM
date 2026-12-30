"""Leave-outs, other choices, honest ranges, growth on the same starts, a chosen other kind. Exact chances as in own.py; only starts are drawn."""
import sys, collections, numpy as np
from own import *
S, w = sys.argv[1], sys.argv[2]; T = int(sys.argv[3]); r = np.random.default_rng(11)
d, O, inv = load(S, w); kind = d['kind']; FN = sorted({x for n in d['names'] for x in n.split(' of ')}); G = 10
def setup(O, kind): 
    ks, I, J, C, n = counts(O, kind); return ks, I, J, C, n
def table(n, s): return [np.stack([1 - np.exp(lc(m0 - s - np.arange(m0 + 1), m) - lc(np.array(m0 - s), m)) for m in M], 1) for m0 in n]
def rows(O, kind, ks, I, J, C, n, s, T, r):
    """one row per start and surviving pair"""
    P, A, D, H = [], [], [], []; tab = table(n, s); k = 0
    for t in range(T):
        for a in range(len(ks)):
            c = r.permutation(np.flatnonzero(kind == ks[a]))[:s]; q = np.arange(len(I))
            for j in c: q = q[O[I[q], j] == O[J[q], j]]
            P.append(q); A.append(np.full(len(q), a)); D.append(np.full(len(q), k)); H.append(tab[a][C[q, a]]); k += 1
    return dict(P=np.concatenate(P), A=np.concatenate(A), D=np.concatenate(D), H=np.concatenate(H), N=k)
def other(R, C, n, ok=None):
    F = C[R['P']] / n; z = np.ones(F.shape, bool) if ok is None else np.tile(ok, (len(F), 1)); z[np.arange(len(F)), R['A']] = False; return (F * z).sum(1) / z.sum(1)
def est(R, o, wt=None, per='start'):
    v = np.ones(len(R['P'])) if wt is None else wt.astype(float)
    if per == 'start': t = np.bincount(R['D'], v, R['N']); v = v / np.where(t > 0, t, 1)[R['D']]
    if v.sum() == 0: return np.nan, np.nan, np.nan, 0
    h = v @ R['H'] / v.sum(); x = v @ o / v.sum(); return worth(x, h), x - h[3], x, (v > 0).sum()
ks, I, J, C, n = setup(O, kind); Rs = {s: rows(O, kind, ks, I, J, C, n, s, T, np.random.default_rng(5)) for s in (5, 30)}; Os = {s: other(Rs[s], C, n) for s in Rs}
say = lambda name, e5, e30: print(f'  {name:<44} after 5: worth {e5[0]:5.1f} minus ten {e5[1]:+.2f} ({e5[3]/T/len(ks):7.1f} pairs a start) | after 30: worth {e30[0]:5.1f} minus ten {e30[1]:+.2f} ({e30[3]/T/len(ks):6.1f})')
def both(name, f, per='start'): e = [est(Rs[s], Os[s], f(s), per) for s in (5, 30)]; say(name, *e); return e
print('=====', w, T, 'starts per home'); base = both('all', lambda s: None); both('weight per pair', lambda s: None, 'pair')
f = C / n; pool = f.mean(1)
for th in (.01, .05, .2): both(f'only pairs failing on at least {th:.0%} overall', lambda s: pool[Rs[s]['P']] >= th)
def deg(s):
    R = Rs[s]; k = R['D'].astype(np.int64) * len(O); u, i, c = np.unique(np.r_[k + I[R['P']], k + J[R['P']]], return_inverse=True, return_counts=True); return 1 / c[i[:len(R['P'])]]
both('one pair per chain (1/partners)', deg)
bad = np.zeros(len(I), np.uint64); z = np.random.default_rng(0).integers(1, 2 ** 63, O.shape[1], dtype=np.uint64)
for j in range(O.shape[1]): bad ^= np.where(O[I, j] != O[J, j], z[j], np.uint64(0))
def pat(s):
    R = Rs[s]; _, h = np.unique(bad[R['P']], return_inverse=True); k = R['D'].astype(np.int64) * (h.max() + 1) + h; u, i, c = np.unique(k, return_inverse=True, return_counts=True); return 1 / c[i]
both('one per set of refuting objects', pat)
single = np.zeros(len(O), bool); single[inv[[i for i, x in enumerate(d['names']) if ' of ' not in x]]] = True; both('both chains a single function', lambda s: (single[I] & single[J])[Rs[s]['P']])
# leave out one function, one kind
def has(fn): m = np.zeros(len(O), bool); m[inv[[i for i, x in enumerate(d['names']) if fn not in x.split(' of ')]]] = True; return m
jf = []
for fn in FN: m = has(fn); mp = m[I] & m[J]; jf.append([est(Rs[s], Os[s], mp[Rs[s]['P']]) for s in (5, 30)])
for t, s in enumerate((5, 30)):
    q = sorted(zip([e[t][0] for e in jf], FN)); print(f'  leave out one function, after {s}: lowest', [(b, round(a, 1)) for a, b in q[:3]], 'highest', [(b, round(a, 1)) for a, b in q[-3:]])
if w == 'bytes': m = has('cap') & has('signed'); say('without cap and signed', *[est(Rs[s], Os[s], (m[I] & m[J])[Rs[s]['P']]) for s in (5, 30)])
jk = []
for a in range(len(ks)):
    e = []; ok = np.arange(len(ks)) != a; alive = C[:, ok].sum(1) > 0
    for s in (5, 30): e.append(est(Rs[s], other(Rs[s], C, n, ok), (Rs[s]['A'] != a) & alive[Rs[s]['P']]))
    jk.append(e); say(f'without file type {ks[a]}', *e)
if w != 'lines':
    text = np.isin(ks, ['.py', '.json']); m = lambda s: text[Rs[s]['A']]
    both('home a text type', lambda s: m(s)); both('home a binary type', lambda s: ~m(s))
    kk = np.where(np.isin(kind, ['.py', '.json']), 'text', 'binary'); ks2, I2, J2, C2, n2 = setup(O, kk); e = []
    for s in (5, 30): R = rows(O, kk, ks2, I2, J2, C2, n2, s, 150, np.random.default_rng(6)); o = other(R, C2, n2); e.append((est(R, o), [est(R, o, R['A'] == a) for a in range(2)]))
    print('  file types merged into text and binary:', ' | '.join(f"after {s}: worth {x[0][0]:.1f}, " + ', '.join(f'home {ks2[a]} {x[1][a][0]:.1f}' for a in range(2)) for s, x in zip((5, 30), e)))
# ranges: jackknife over functions, over kinds, over tenths of the objects; the registered way = chains and starts
gr = np.zeros(len(kind), int)
for k in ks: q = np.flatnonzero(kind == k); gr[r.permutation(q)] = np.arange(len(q)) % G
jo = []
for g in range(G):
    k2 = kind[gr != g]; O2 = O[:, gr != g]; _, _, _, Cx, nx = setup(O2, k2); al = Cx.sum(1) > 0; e = []
    for s in (5, 30): R = rows(O2, k2, ks, I, J, Cx, nx, s, max(20, T // 4), np.random.default_rng(5)); e.append(est(R, other(R, Cx, nx), al[R['P']]))
    jo.append(e)
def reg(B=400):
    out = np.zeros((B, 2, 2)); L = [np.bincount(Rs[s]['D'], minlength=Rs[s]['N']) for s in (5, 30)]
    for b in range(B):
        W = np.bincount(r.integers(len(O), size=len(O)), minlength=len(O)); D = np.bincount(r.integers(Rs[5]['N'], size=Rs[5]['N']), minlength=Rs[5]['N'])
        for t, s in enumerate((5, 30)): R = Rs[s]; v = W[I[R['P']]] * W[J[R['P']]] * D[R['D']] / L[t][R['D']]; h = v @ R['H'] / v.sum(); x = v @ Os[s] / v.sum(); out[b, t] = worth(x, h), x - h[3]
    return out
se = lambda x, c=1: np.sqrt((len(x) - 1) / len(x) * ((np.array(x) - np.mean(x)) ** 2).sum())
B = reg(100 if w == 'lines' else 400); q = lambda v: '[%.2f, %.2f]' % tuple(np.nanquantile(v, [.025, .975])); lw = lambda E, t: np.log2([e[t][0] for e in E]); mt = lambda E, t: [e[t][1] for e in E]
for t, s in enumerate((5, 30)):
    a, b, c = (se(lw(E, t)) for E in (jf, jk, jo)); u, v, y = (se(mt(E, t)) for E in (jf, jk, jo)); x = np.log2(base[t][0])
    print(f'  after {s}: worth {base[t][0]:.1f}, registered way {q(B[:, t, 0])}; minus ten {base[t][1]:+.2f} {q(B[:, t, 1])}. Factor (1.96 se of log): functions x{2 ** (1.96 * a):.1f}, kinds x{2 ** (1.96 * b):.1f}, objects x{2 ** (1.96 * c):.1f}; minus ten +-: functions {1.96 * u:.2f}, kinds {1.96 * v:.2f}, objects {1.96 * y:.2f}')
g = np.log2(B[:, 1, 0] / B[:, 0, 0]); gj = [se(lw(E, 1) - lw(E, 0)) for E in (jf, jk, jo)]; print(f'  growth factor 30 against 5: {base[1][0] / base[0][0]:.1f}, same chains and starts drawn together {[round(float(2 ** z), 2) for z in np.nanquantile(g, [.025, .975])]}; factor by functions x{2 ** (1.96 * gj[0]):.1f}, kinds x{2 ** (1.96 * gj[1]):.1f}, objects x{2 ** (1.96 * gj[2]):.1f}')
# the other kind chosen: best one on half of the chains, judged on pairs inside the other half; and one object of EACH other kind against as many home objects
for s in (5, 30):
    R = Rs[s]; W = []; V = []; pick = collections.Counter()
    for t in range(20):
        half = r.random(len(O)) < .5; tr, te = (half[I] & half[J])[R['P']], (~half[I] & ~half[J])[R['P']]; F = f[R['P']]; o = np.zeros(len(F)); ol = Os[s]
        for a in range(len(ks)):
            m = R['A'] == a
            if (m & tr).sum() == 0: o[m] = ol[m]; continue
            v = np.bincount(R['D'], tr * m, R['N']); v = (tr * m) / np.where(v > 0, v, 1)[R['D']]; sc = v @ F; sc[a] = -1; b = int(sc.argmax()); pick[f'{ks[a]}>{ks[b]}'] += 1; o[m] = F[m, b]
        W.append(est(R, o, te)); V.append(est(R, ol, te))
    print(f'  after {s}: kind chosen on half the chains, judged on the other half: worth {np.median([x[0] for x in W]):.1f} ({min(x[0] for x in W):.1f} to {max(x[0] for x in W):.1f}), minus ten {np.mean([x[1] for x in W]):+.2f}; by lot, same halves {np.median([x[0] for x in V]):.1f}. Picks', dict(pick.most_common(7)))
    F = 1 - f[R['P']]; F[np.arange(len(F)), R['A']] = 1; e = est(R, 1 - F.prod(1)); print(f'          one object of each of the {len(ks) - 1} other kinds together catches {e[2]:.2f}: worth {e[0]:.1f} home objects (top of the scale 50)')
