"""Own judge for MISSING1. No drawing of starts: a pair of chains weighs its exact chance to pass START home objects.
gain[h,o] = expected share refuted by one object of o, minus share refuted by M more home objects, among pairs that passed START."""
import sys, os, pickle, numpy as np
from math import comb
D = pickle.load(open(os.path.join(sys.argv[1], 'm1.pkl'), 'rb')); TEXT = {'.ctb', '.dectest', '.man', '.mfl', '.pyi', '.tcl'}   # whole files with under 2% bytes over 127; every other type has 18% or more
WS = ('pairs', 'phrases', 'bits')
class World:
    def __init__(s, w):
        d = D[w]; s.name = w; s.ks = np.unique(d['kind']); s.K = len(s.ks); t = ~d['ref']; s.O = d['O'][:, t]; s.kind = d['kind'][t]; s.parts, s.nf = d['parts'], len(d['funs']); s.funs = d['funs']; s.S = d['S']; s.traits = d['traits']; s.Tref, s.kref, s.Tuse = d['T'][:, d['ref']], d['kind'][d['ref']], d['T'][:, t]
        s.f = np.array([[s.Tref[q, s.kref == k].mean() for k in s.ks] for q in range(len(s.traits))]); s.I, s.J = np.triu_indices(len(s.O), 1); s.n = np.array([(s.kind == k).sum() for k in s.ks])
        s.C = np.stack([sum(((s.O[s.I, x] != s.O[s.J, x]).astype(np.int16) for x in np.flatnonzero(s.kind == k))) for k in s.ks], 1); s.off = ~np.eye(s.K, dtype=bool); s.fam = np.array([k in TEXT for k in s.ks]); s.g = s.gain()
    def gain(s, w=None, start=5, m=10, keep=None):          # ratio of sums; w: weight of each function
        v = np.ones(len(s.I)) if w is None else s.pw(w)
        if keep is not None: v = v * keep
        G = np.full((s.K, s.K), np.nan)
        for h in range(s.K):
            n = s.n[h]; ps = np.array([comb(n - k, start) / comb(n, start) for k in range(n + 1)]); pm = np.array([comb(n - k, start + m) / comb(n, start + m) for k in range(n + 1)]); c = s.C[:, h]; a = v * ps[c]; t = a.sum(); G[h] = (a @ (s.C / s.n)) / t - (1 - (v * pm[c]).sum() / t)
        return G
    def pw(s, w): W = np.where(s.parts >= 0, w[s.parts], 1).prod(1); return W[s.I] * W[s.J]
    def flags(s, at_least=.2, never=0, traits=None): f = s.f if traits is None else s.f[traits]; return ((f[:, :, None] <= never) & (f[:, None, :] >= at_least)).any(0) & s.off
def m(G, M): return G[M].mean() if M.any() else np.nan
if __name__ == '__main__':
    W = {w: World(w) for w in WS}; fmt = lambda x: 'none' if np.isnan(x) else f'{x:+.2f}'
    print('1. MAIN FIGURES, own judge: flagged / not / difference / rival'); tot = []
    for w, s in W.items():
        F = s.flags(); U = s.off & ~F; dist = np.abs(s.S[:, None] - s.S[None]).sum(2); dist[~s.off] = -1; R = np.zeros_like(F); R.ravel()[np.argsort(-dist.ravel(), kind='stable')[:F.sum()]] = True
        r = [m(s.g, F), m(s.g, U), m(s.g, F) - m(s.g, U), m(s.g, F) - m(s.g, R)]; tot.append(r); print(f'   {w:8} n={F.sum():3} ', *map(fmt, r), f'| beats ten: flagged {(s.g[F] > 0).mean():.0%}, not {(s.g[U] > 0).mean():.0%}')
    print('   together     ', *map(fmt, np.mean(tot, 0)))
    print('2. FAMILIES in pairs and bits (text = whole files under 2% bytes over 127)')
    for w in ('pairs', 'bits'):
        s = W[w]; F = s.flags(); A = {'text->binary': s.fam[:, None] & ~s.fam[None], 'text->text': s.fam[:, None] & s.fam[None] & s.off, 'binary->binary': ~s.fam[:, None] & ~s.fam[None] & s.off, 'binary->text': ~s.fam[:, None] & s.fam[None]}; print('  ', w)
        for n, M in A.items(): print(f'      {n:15} {M.sum():3} pairs, gain {fmt(m(s.g, M))} | flagged {(M & F).sum():3}: {fmt(m(s.g, M & F))} | not flagged {(M & ~F).sum():3}: {fmt(m(s.g, M & ~F))} | beats ten: flagged {(s.g[M & F] > 0).sum()}, not {(s.g[M & ~F] > 0).sum()}', ('  flagged: ' + '; '.join(f'{s.ks[a]}<{s.ks[b]} {s.g[a, b]:+.2f} ({",".join(s.traits[q] for q in range(len(s.traits)) if s.f[q, a] == 0 and s.f[q, b] >= .2)})' for a, b in zip(*np.nonzero(M & F)))) if n != 'text->binary' else '')
        B = A['text->binary']; print(f"      rule 'text home, binary other': {fmt(m(s.g, B))} against {fmt(m(s.g, s.off & ~B))}, difference {fmt(m(s.g, B) - m(s.g, s.off & ~B))}; the flag's difference {fmt(m(s.g, F) - m(s.g, s.off & ~F))}; share of variance of gain explained: family {np.corrcoef(B[s.off], s.g[s.off])[0, 1] ** 2:.2f}, flag {np.corrcoef(F[s.off], s.g[s.off])[0, 1] ** 2:.2f}")
    print('3. DROP TRAITS: together flagged / not / difference, n flagged per world')
    def show(name, sel, **k):
        o = []; ns = []
        for w, s in W.items():
            F = s.flags(traits=[q for q, t in enumerate(s.traits) if sel(w, t)], **k); ns.append(int(F.sum())); o.append((m(s.g, F), m(s.g, s.off & ~F)))
        o = np.array(o); print(f'   {name:34}', ns, 'flagged', *map(fmt, o[:, 0]), '| difference', *map(fmt, o[:, 0] - o[:, 1]))
    show('all traits', lambda w, t: True)
    for w in WS:
        for t in W[w].traits: show(f'without {w}.{t}', lambda a, b, w=w, t=t: (a, b) != (w, t))
    high = {('pairs', 'over_32767'), ('bits', 'top_bit'), ('bits', 'first')}; zero = {('pairs', 'zero'), ('pairs', 'low_zero'), ('pairs', 'all_small'), ('bits', 'empty_byte'), ('bits', 'all_zero'), ('bits', 'run_of_10'), ('bits', 'few_ones')}
    ones = {('pairs', 'both_bytes_same'), ('bits', 'full_byte'), ('bits', 'more_ones')}
    show('without high bits', lambda w, t: (w, t) not in high); show('without zeros', lambda w, t: (w, t) not in zero); show('without high bits and zeros', lambda w, t: (w, t) not in high | zero); show('  and without full/more ones', lambda w, t: (w, t) not in high | zero | ones); show('only high bits', lambda w, t: (w, t) in high); show('only zeros', lambda w, t: (w, t) in zero)
    print('   each trait alone: pairs of kinds it flags, gain, homes; of these outside text->binary')
    for w, s in W.items():
        for q, t in enumerate(s.traits):
            F = s.flags(traits=[q]); N = F & ~(s.fam[:, None] & ~s.fam[None]) if w != 'phrases' else F
            if F.any(): print(f'      {w}.{t:16} {F.sum():3} {fmt(m(s.g, F))} homes {F.any(1).sum()} | outside {N.sum():3} {fmt(m(s.g, N))}')
    print('4. SETTINGS: flagged mean, difference (pairs, phrases, bits), together')
    def sett(name, fl={}, ga={}, homew=False, **_):
        o = []
        for w, s in W.items():
            F = s.flags(**fl); U = s.off & ~F; g = s.gain(**ga) if ga else s.g
            a = lambda M: np.mean([g[h][M[h]].mean() for h in range(s.K) if M[h].any()]) if homew else m(g, M)
            o.append((a(F), a(U), F.sum()))
        o = np.array(o); print(f'   {name:30} n', o[:, 2].astype(int), 'flagged', *map(fmt, o[:, 0]), '| diff', *map(fmt, o[:, 0] - o[:, 1]), '| together', fmt(o[:, 0].mean()), fmt((o[:, 0] - o[:, 1]).mean()))
    for x in (.02, .05, .1, .2, .3, .5): sett(f'at least {x}', dict(at_least=x))
    for x in (.015, .03, .05, .1): sett(f'seen at most {x}', dict(never=x))
    for x in (1, 2, 5, 10, 20): sett(f'against {x} more home', ga=dict(m=x))
    for x in (2, 3, 5, 10, 20): sett(f'start {x}', ga=dict(start=x))
    sett('each home weighs the same', homew=True)
    for lim in (.01, .02, .05):
        o = []
        for w, s in W.items(): F = s.flags(); g = s.gain(keep=s.C.sum(1) >= lim * s.O.shape[1]); o.append((m(g, F), m(g, F) - m(g, s.off & ~F)))
        print(f'   pairs differing on under {lim:.0%} of all objects dropped: together', *map(fmt, np.mean(o, 0)))
    print('   leave one home type out, lowest and highest flagged mean:', {w: tuple(np.round((min(v), max(v)), 2).tolist()) for w, s in W.items() for v in [[m(s.g[np.arange(s.K) != h], s.flags()[np.arange(s.K) != h]) for h in range(s.K)]]})
