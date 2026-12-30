"""Rivals, conditional tests, honest ranges, facts behind the gain. python rivals.py <cache folder>"""
import sys, numpy as np
from own import *
W = {w: World(w) for w in WS}; fmt = lambda x: 'none' if np.isnan(x) else f'{x:+.2f}'; rng = np.random.default_rng(7)
def sets(w):                                              # symbols in each reference object
    d = D[w]; o = []
    for x, q in zip(d['obj'], d['ref']):
        if q: o.append({min(ord(c), 256) for c in ' '.join(x)} if w == 'phrases' else {v for y in x for v in (y & 255, y >> 8)} if w == 'pairs' else {int(''.join(map(str, x[i:i + 8])), 2) for i in range(0, 48, 8)})
    B = np.zeros((len(o), 257), bool)
    for i, a in enumerate(o): B[i, list(a)] = True
    return B
B = {w: sets(w) for w in WS}
def rivals(w):
    s = W[w]; S, k = s.S, s.kref; b = B[w]; seen = np.array([b[k == a].any(0) for a in s.ks]); ent = -(S * np.log(np.where(S > 0, S, 1))).sum(1); eps = (S + 1e-4) / (S + 1e-4).sum(1, keepdims=True); mid = (S[:, None] + S[None]) / 2; lg = lambda a, c: (a * np.log(np.where(a > 0, a, 1) / np.where(c > 0, c, 1))).sum(2)
    alien = np.array([[(b[k == s.ks[o]] & ~seen[h]).any(1).mean() for o in range(s.K)] for h in range(s.K)])     # share of other objects with a symbol the home never shows
    return dict(flag_max=np.array([[max([s.f[q, o] for q in range(len(s.f)) if s.f[q, h] == 0], default=0) for o in range(s.K)] for h in range(s.K)]), unseen_mass=np.array([[S[o][~seen[h]].sum() for o in range(s.K)] for h in range(s.K)]), unseen_objects=alien, entropy_step=ent[None] - ent[:, None], more_symbols=(seen.sum(1)[None] - seen.sum(1)[:, None]).astype(float), KL=lg(np.broadcast_to(eps[None], mid.shape), np.broadcast_to(eps[:, None], mid.shape)), JS=(lg(np.broadcast_to(S[None], mid.shape), mid) + lg(np.broadcast_to(S[:, None], mid.shape), mid)) / 2, L1_theirs=np.abs(S[:, None] - S[None]).sum(2), text_to_binary=(s.fam[:, None] & ~s.fam[None]).astype(float))
def top(X, s, n): Y = np.where(s.off, X, -np.inf); M = np.zeros_like(s.off); M.ravel()[np.argsort(-Y.ravel(), kind='stable')[:n]] = True; return M
def auc(X, s): x, y = X[s.off], s.g[s.off] > 0; return np.nan if not y.any() else ((x[y][:, None] > x[~y][None]).mean() + .5 * (x[y][:, None] == x[~y][None]).mean())
RV = {w: rivals(w) for w in WS}
print('1. RIVALS: gain of as many pairs as the flag marks (pairs 47, phrases 12, bits 43), together | correlation with gain | chance to order right who beats ten')
print('   flag itself ', *[fmt(m(W[w].g, W[w].flags())) for w in WS], '| together', fmt(np.mean([m(W[w].g, W[w].flags()) for w in WS])))
for r in RV['bits']:
    a = [m(W[w].g, top(RV[w][r], W[w], W[w].flags().sum())) for w in WS]; print(f'   {r:15}', *map(fmt, a), '| together', fmt(np.mean(a)), '|', *[fmt(np.corrcoef(RV[w][r][W[w].off], W[w].g[W[w].off])[0, 1]) if RV[w][r][W[w].off].std() > 0 else 'none' for w in WS], '|', *[fmt(auc(RV[w][r], W[w])) for w in WS])
print('   without any list: "a byte or sign the home never shows, in at least x of the other objects": n, flagged gain, difference')
for x in (.2, .5, .8, .9): print(f'     {x}', *[(int(M.sum()), fmt(m(W[w].g, M)), fmt(m(W[w].g, M) - m(W[w].g, W[w].off & ~M))) for w in WS for M in [(RV[w]['unseen_objects'] >= x) & W[w].off]])
print('2. RANDOM TRAITS instead of the list: ten traits "holds one of c random byte values", 300 lists')
for c in (4, 16, 64):
    for w in ('pairs', 'bits'):
        s = W[w]; o = []
        for _ in range(300):
            f = np.array([[B[w][s.kref == k][:, z].any(1).mean() for k in s.ks] for z in [rng.choice(256, c, replace=False) for _ in range(10)]]); F = ((f[:, :, None] == 0) & (f[:, None] >= .2)).any(0) & s.off
            if F.sum() >= 8: o.append((F.sum(), m(s.g, F), m(s.g, F) - m(s.g, s.off & ~F)))
        print(f'   c={c:2} {w:6} usable lists {len(o)}; median n, gain, difference', *(np.round(np.median(o, 0), 2).tolist() if o else ''))
print('3. IS THE FLAG INFORMATIVE BEYOND family / home / other?')
def beyond(s, F, g, cells):                               # mean over cells of family pairs, weighted by the smaller count
    a = [(g[c & F].mean() - g[c & ~F].mean(), min((c & F).sum(), (c & ~F).sum())) for c in cells if (c & F).any() and (c & ~F).any()]; return sum(x * n for x, n in a) / sum(n for _, n in a) if a else np.nan
def cells(s): return [np.outer(s.fam == a, s.fam == b) & s.off for a in (True, False) for b in (True, False)]
def permp(s, stat, groups, n=4000):
    F0 = s.flags() | False; t = stat(F0); v = []
    for _ in range(n):
        p = np.arange(s.K)
        for g in groups: p[g] = rng.permutation(g)
        v.append(stat(F0[p][:, p] & s.off))
    v = np.array(v); v = v[~np.isnan(v)]; return t, (1 + (v >= t - 1e-12).sum()) / (len(v) + 1), v.mean()
PV = {}
for w, s in W.items():
    diff = lambda F: m(s.g, F) - m(s.g, s.off & ~F); allg = [np.arange(s.K)]; fam = [np.flatnonzero(s.fam), np.flatnonzero(~s.fam)] if w != 'phrases' else allg; x = permp(s, diff, allg); y = permp(s, diff, fam)
    print(f'   {w:8} difference {x[0]:+.2f}; types dealt out freely p {x[1]:.4f} (mean {x[2]:+.2f}); within text and within binary p {y[1]:.4f} (mean of dealt-out {y[2]:+.2f})')
    if w != 'phrases': z = permp(s, lambda F: beyond(s, F, s.g, cells(s)), fam); print(f'            flag against no flag inside the same family cell {z[0]:+.2f}, p {z[1]:.3f}')
    F = s.flags(); hom = [(str(s.ks[h]), int(F[h].sum()), round(s.g[h][F[h]].mean() - s.g[h][s.off[h] & ~F[h]].mean(), 2)) for h in range(s.K) if F[h].any() and (s.off[h] & ~F[h]).any()]; print('            within each home, flagged minus not:', hom, 'mean', fmt(np.mean([q[2] for q in hom])))
    X = np.zeros((s.off.sum(), 2 * s.K)); a, b = np.nonzero(s.off); X[np.arange(len(a)), a] = 1; X[np.arange(len(a)), s.K + b] = 1; hat = X @ np.linalg.pinv(X); rs = lambda v: v - hat @ v; y = s.g[s.off]; f = F[s.off].astype(float); print(f'            home mean + other mean explain {1 - rs(y).var() / y.var():.2f} of the variance; flag effect left {(rs(f) @ rs(y)) / (rs(f) @ rs(f)):+.2f}')
s = W['bits']; i = list(s.ks).index('.mfl'); print('   bits, other = .mfl, by home:', {str(s.ks[h]): round(float(s.g[h, i]), 2) for h in range(s.K) if h != i}); s = W['pairs']; i = list(s.ks).index('.mfl'); print('   pairs, other = .mfl, by home:', {str(s.ks[h]): round(float(s.g[h, i]), 2) for h in range(s.K) if h != i})
print('4. RANGES: functions and types redrawn, a type drawn once for all worlds that use it (600 draws)')
types = sorted({k for s in W.values() for k in s.ks}); fam = np.array([k in TEXT or k not in W['pairs'].ks for k in types]); FG = {w: [s.gain(np.ones(s.nf))] + [s.gain(rng.multinomial(s.nf, np.ones(s.nf) / s.nf).astype(float)) for _ in range(150)] for w, s in W.items()}
masks = {w: dict(F=s.flags(), U=s.off & ~s.flags(), T=(s.fam[:, None] & ~s.fam[None]), N=s.off & ~(s.fam[:, None] & ~s.fam[None]), R=top(RV[w]['L1_theirs'], s, s.flags().sum()), A=top(RV[w]['unseen_objects'], s, s.flags().sum()), E=top(RV[w]['entropy_step'], s, s.flags().sum()), S=top(RV[w]['more_symbols'], s, s.flags().sum())) for w, s in W.items()}
def draw(b, strat):
    if strat: c = np.zeros(len(types)); [np.add.at(c, rng.choice(q, len(q)), 1) for q in (np.flatnonzero(fam), np.flatnonzero(~fam))]
    else: c = rng.multinomial(len(types), np.ones(len(types)) / len(types)).astype(float)
    if b == 0: c[:] = 1
    out = {}
    for w, s in W.items():
        cc = np.array([c[types.index(k)] for k in s.ks]); ww = np.outer(cc, cc); G = FG[w][0 if b == 0 else rng.integers(1, 151)]
        for k, M in masks[w].items(): q = (ww * M).sum(); out[w, k] = (G * M * ww).sum() / q if q else np.nan
    return out
for strat in (False, True):
    dr = [draw(b, strat) for b in range(601)]; get = lambda ws, k, l=None: np.array([np.mean([d[w, k] - (d[w, l] if l else 0) for w in ws]) for d in dr]); sh = lambda v: f'{v[0]:+.2f} [{np.nanquantile(v[1:], .025):+.2f}, {np.nanquantile(v[1:], .975):+.2f}]'; two = ('pairs', 'bits')
    print('   types redrawn', 'within text and binary' if strat else 'freely', '| flagged', sh(get(WS, 'F')), '| difference', sh(get(WS, 'F', 'U')), '| flag minus: their rival', sh(get(WS, 'F', 'R')), ', objects with an unseen symbol', sh(get(WS, 'F', 'A')), ', entropy step', sh(get(WS, 'F', 'E')), ', more symbols', sh(get(WS, 'F', 'S')))
    print('      pairs and bits only: flagged', sh(get(two, 'F')), '| text->binary', sh(get(two, 'T')), '| flag minus text->binary', sh(get(two, 'F', 'T')), '| difference made by flag minus difference made by the family rule', sh(get(two, 'F', 'U') - get(two, 'T', 'N')))
print('5. FACTS: what refutes, for flagged pairs of kinds')
for w, s in W.items():
    F = s.flags(); n = len(s.O[0]); Dm = None
    for h in np.flatnonzero(F.any(1)):
        nn = s.n[h]; ps = np.array([comb(nn - k, 5) / comb(nn, 5) for k in range(nn + 1)])[s.C[:, h]]; oth = F[h]; use = (ps > 0) & (s.C[:, oth].sum(1) > 0); v = ps * (s.C[:, oth] / s.n[oth]).mean(1); v = v[use]; Df = s.O[s.I[use]] != s.O[s.J[use]]
        miss = [q for q in range(len(s.traits)) if s.f[q, h] == 0]; pat, inv = np.unique(np.packbits(Df, axis=1), axis=0, return_inverse=True); c = np.bincount(inv.ravel(), v); c = np.sort(c / c.sum())[::-1]
        only = {s.traits[q]: round(float(v[~(Df & ~s.Tuse[q]).any(1)].sum() / v.sum()), 2) for q in miss}
        print(f'   {w:8}{s.ks[h]:9} pairs of chains {use.sum():6}, different patterns of refuting {len(pat):6}, effective number {1 / (c ** 2).sum():7.0f} | share refuted only by objects with the trait:', {k: v for k, v in only.items() if v >= .03})
print('5b. SHARE of what one other object refutes (flagged pairs) that comes from chains no object refutes without a byte over 127 / a zero byte / either; and share of flagged other objects having either')
for w in ('pairs', 'bits'):
    s = W[w]; F = s.flags(); bb = np.array([(max(v) > 127, 0 in v) for x, q in zip(D[w]['obj'], D[w]['ref']) if not q for v in [[u for y in x for u in (y & 255, y >> 8)] if w == 'pairs' else [int(''.join(map(str, x[i:i + 8])), 2) for i in range(0, 48, 8)]]]); bb = np.c_[bb, bb.any(1)]; out = {}
    for h in np.flatnonzero(F.any(1)):
        nn = s.n[h]; ps = np.array([comb(nn - k, 5) / comb(nn, 5) for k in range(nn + 1)])[s.C[:, h]]; v = ps * (s.C[:, F[h]] / s.n[F[h]]).mean(1); u = v > 0; Df = s.O[s.I[u]] != s.O[s.J[u]]; out[str(s.ks[h])] = [round(float(v[u][~(Df & ~bb[:, c]).any(1)].sum() / v.sum()), 2) for c in range(3)] + [round(float(np.mean([bb[s.kind == k, 2].mean() for k in s.ks[F[h]]])), 2)]
    print('  ', w, out)
print('6. FUNCTIONS written next to a trait left out')
near = dict(pairs=('size', 'clip', 'shift', 'nega', 'full', 'low', 'high', 'unlike', 'sort', 'even', 'folded', 'length'), phrases=('once', 'counts', 'alpha', 'numbers', 'named', 'long', 'sort', 'head', 'tail'), bits=('top', 'no_top', 'fill8', 'sort', 'sort8', 'runs', 'first', 'every'))
r = []
for w, s in W.items(): g = s.gain(np.array([f not in near[w] for f in s.funs], float)); F = s.flags(); r.append((m(g, F), m(g, s.off & ~F), m(g, masks[w]['T'])))
print('   flagged', *[fmt(a[0]) for a in r], '| not', *[fmt(a[1]) for a in r], '| text->binary', *[fmt(a[2]) for a in r], '| together flagged', fmt(np.mean([a[0] for a in r])), 'difference', fmt(np.mean([a[0] - a[1] for a in r])))
print('7. INSIDE each family cell: flagged minus not flagged (counts)')
for w in ('pairs', 'bits'):
    s = W[w]; F = s.flags()
    for n, c in zip(('text->text', 'text->binary', 'binary->text', 'binary->binary'), cells(s)): print(f'   {w:6} {n:15} {fmt(m(s.g, c & F) - m(s.g, c & ~F))} ({(c & F).sum()} / {(c & ~F).sum()})', 'not flagged:', {f'{s.ks[a]}<{s.ks[b]}': round(float(s.g[a, b]), 2) for a, b in zip(*np.nonzero(c & ~F))} if n == 'text->binary' else '')
print('8. FLAG after home mean and other mean are taken out, types dealt out freely')
for w, s in W.items():
    a, b = np.nonzero(s.off); X = np.zeros((len(a), 2 * s.K)); X[np.arange(len(a)), a] = 1; X[np.arange(len(a)), s.K + b] = 1; H = X @ np.linalg.pinv(X); y = s.g[s.off]; y = y - H @ y
    def st(F): f = F[s.off].astype(float); f = f - H @ f; return (f @ y) / (f @ f) if f @ f > 1e-9 else np.nan
    print('  ', w, 'effect {:+.2f}, p {:.3f} (dealt-out mean {:+.2f})'.format(*permp(s, st, [np.arange(s.K)])))
print('9. ONE-TRAIT list "a byte over 127" (never in home, 20% of other) against the whole list, difference flagged minus not')
for w in ('pairs', 'bits'):
    s = W[w]; hi = np.array([(B[w][s.kref == k][:, 128:256].any(1)).mean() for k in s.ks]); M = (hi[:, None] == 0) & (hi[None] >= .2) & s.off; F = s.flags(); print('  ', w, int(M.sum()), 'pairs, gain', fmt(m(s.g, M)), 'difference', fmt(m(s.g, M) - m(s.g, s.off & ~M)), '| whole list', fmt(m(s.g, F) - m(s.g, s.off & ~F)), '| flagged by the list only:', {f'{s.ks[a]}<{s.ks[b]}': round(float(s.g[a, b]), 2) for a, b in zip(*np.nonzero(F & ~M))})
