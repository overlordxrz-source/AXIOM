"""Scores X14: python score14.py SEED... Three questions, three separate verdicts, in this order: direct matching, transitive composition, downstream rule transfer. Margins and order are fixed in research/preregistrations/X14.md.
All intervals are 95% t intervals over seeds; part A also resamples the blind families (each pair counts with the product of its two families' weights)."""
import sys, json, os, numpy as np; from scipy import stats
D = os.environ.get('X14_OUT', 'results/X14'); NET = ('true', 'none', 'same', 'untrained', 'met', 'ref'); CONV = ('pca', 'ica', 'isomap', 'isomap_ica', 'gw', 'memory', 'memory_c'); ARMB = ('chain1', 'chain2', 'mid1', 'mid2', 'cut', 'direct1')
MA, MB, MR, MC = 5., 5., 2., 2.          # smallest gains that count, in points: matching A, composition B, rule transfer A, rule transfer B
def ci(v, q=.975): v = np.asarray(v, float); m = v.mean(); h = stats.t.ppf(q, len(v) - 1) * v.std(ddof=1) / len(v) ** .5; return m, m - h, m + h
def show(n, v): m, a, b = ci(v); print(f'  {n:44s}{m:+7.2f}  [{a:+.2f}, {b:+.2f}]  >0: {int((np.asarray(v) > 0).sum())}/{len(v)}'); return m, a, b
def load(seeds, nf=12, n=2, steps=16000):
    assert sorted(seeds) == list(range(6)) or os.environ.get('X14_TEST') == '1', 'registered seeds are 0 to 5'; R = {}
    for s in seeds:
        for w in ('A_asym', 'A_sym', 'A_new', 'B'):
            e = json.load(open(f'{D}/{w}_{s}.json')); assert e['seed'] == s and e['what'] == w and (not e['env'] or os.environ.get('X14_TEST') == '1'), (w, s); r = e['rec']; assert len(r) == (128 if w == 'B' else nf * (nf - 1) * n // 2), (w, s, len(r))
            assert all(np.isfinite(v) for q in r for m in q['r'].values() for v in m.values()), (w, s, 'not finite'); R[w, s] = r
            if w != 'B': assert len({frozenset((q['a'], q['b'])) for q in r}) == nf * (nf - 1) // 2
        for m in NET[:3] + ('met',) + ARMB: t = json.load(open(f'{D}/train_{s}_{m}.json')); assert t['seed'] == s and t['arm'] == m and (t['steps'] == steps and not t['env'] or os.environ.get('X14_TEST') == '1'), (m, s)
    return R
def fam_interval(R, seeds, f, nb=4000):
    """seeds and blind families resampled together"""
    K = sorted({q['a'] for q in R['A_asym', seeds[0]]} | {q['b'] for q in R['A_asym', seeds[0]]}); ix = {k: i for i, k in enumerate(K)}; T = np.zeros((len(seeds), len(K), len(K))); N = T.copy()
    for i, s in enumerate(seeds):
        for q in R['A_asym', s]: a, b = ix[q['a']], ix[q['b']]; T[i, a, b] += f(q['r']); N[i, a, b] += 1
    r = np.random.default_rng(1414); o = []
    for _ in range(nb): w = np.bincount(r.integers(len(K), size=len(K)), minlength=len(K)).astype(float); ww = w[:, None] * w[None]; sd = r.integers(len(seeds), size=len(seeds)); o.append(np.mean([(T[i] * ww).sum() / (N[i] * ww).sum() for i in sd]))
    return np.percentile(o, [2.5, 97.5]), {k: round(float(((T[:, i].sum() + T[:, :, i].sum()) / (N[:, i].sum() + N[:, :, i].sum()))), 1) for k, i in ix.items()}
def verdict(gain, rivals, wide_lo, control, margin, leak_ok, best_hi):
    """gain, control: (mean, lo, hi) against `none`; best_hi: upper end for the better reading of `true` (a negative label needs both); rivals: lower ends of the other comparisons that must hold"""
    if not leak_ok: return 'NO CLAIM (leak check failed)'
    if control[0] < margin or control[1] <= 0: return 'UNINFORMATIVE (positive control too weak)'
    if gain[0] >= margin and gain[1] > 0 and min(rivals) > 0 and wide_lo > 0: return 'SUPPORTED'
    if max(gain[2], best_hi) < margin: return 'NO USEFUL GAIN'
    return 'UNDECIDED'
def composed(own, each, level, mid, control, cutnull, margin):
    """own: (mean, lo, hi) of own-twist minus other-twist on the endpoint link, both networks; each: lower ends for chain1 and chain2 alone; level: lower end of the own partner's level; mid: lower end of chains minus middle-only networks; cutnull: 99% interval"""
    if control[0] < 2 * margin or control[1] <= 0: return 'UNINFORMATIVE (direct pairing did not teach the twist)'
    if cutnull[1] > 0 or cutnull[2] < 0: return 'NO CLAIM (networks never shown the bridge prefer a twist)'
    if own[0] >= margin and own[1] > 0 and min(each) > 0 and level > 50: return 'SUPPORTED' if mid > 0 else 'GAIN, OUTER LINKS NOT SHOWN TO MATTER'
    if own[2] < margin: return 'NO USEFUL COMPOSITION'
    return 'UNDECIDED'
def main(seeds):
    R = load(seeds); A = lambda w, n, q: np.array([np.mean([e['r'][n][q] for e in R[w, s]]) for s in seeds]); B = lambda m, q, L: np.array([np.mean([e['r'][m][q] for e in R['B', s] if e['link'] in L]) for s in seeds]); sys_ = [n for n in R['A_asym', seeds[0]][0]['r'] if n not in ('oracle', 'leak')]
    print('## Leak checks. twin: partners scrambled, 50 expected; rules: symmetric population, accuracy minus its average over the 48 relative symmetries, 0 expected. Alarm above z = 3.09'); ok = True; caught = []
    for n in sys_ + ['leak']:
        z = []
        for v in (np.concatenate([[e['r'][n]['twin'] - 50 for e in R[w, s]] for w in ('A_asym', 'A_sym', 'A_new') for s in seeds]), np.array([e['r'][n]['acc'] - e['r'][n]['cen'] for s in seeds for e in R['A_sym', s]])): z.append((v.mean(), v.mean() / (v.std(ddof=1) / len(v) ** .5)))
        al = [q[1] > 3.09 for q in z]; print(f'  {n:14s} twin {z[0][0]:+.2f} (z {z[0][1]:+.1f})   rules {z[1][0]:+.2f} (z {z[1][1]:+.1f})' + ('   ALARM' if any(al) else '')); caught = al if n == 'leak' else caught; ok &= n == 'leak' or not any(al)
    ok = bool(ok and all(caught)); print('  deliberate leaks noticed:', caught, '| passed:', ok); V = {}
    for q, name, mg in (('match', '1. DIRECT MATCHING of two unfamiliar families: percentile of the true partner (50 = chance)', MA), ('acc', '3a. RULE TRANSFER between two unfamiliar families: accuracy on J after 64 answers on I (50 = chance)', MR)):
        print('\n##', name); best = lambda n: max((n, n + '_c'), key=lambda v: A('A_asym', v, q).mean()); pick = {n: best(n) for n in NET if n not in ('true', 'ref')}; pick.update(true='true', ref='ref'); cv = max(CONV, key=lambda v: A('A_asym', v, q).mean()); tr = A('A_asym', 'true', q)
        for n in ('met', 'ref', 'true', 'none', 'same', 'untrained'): print(f'  {n:10s} ({pick[n]:12s}) {A("A_asym", pick[n], q).mean():6.1f}')
        print(f'  conventional ({cv}) {A("A_asym", cv, q).mean():6.1f}  | all:', {c: round(float(A('A_asym', c, q).mean()), 1) for c in CONV}, '| oracle', round(float(A('A_asym', 'oracle', q).mean()), 1))
        d = {n: show(f'true - {pick[n]}', tr - A('A_asym', pick[n], q)) for n in ('none', 'same', 'untrained', 'ref', 'met')}; dc = show(f'true - best conventional ({cv})', tr - A('A_asym', cv, q)); tb = A('A_asym', best('true'), q); bh = ci(tb - A('A_asym', pick['none'], q))[2]; bc = ci(tb - A('A_asym', cv, q))[2]; ct = show('positive control: met - none', A('A_asym', pick['met'], q) - A('A_asym', pick['none'], q)); (lo, hi), fam = fam_interval(R, seeds, lambda r: r['true'][q] - r[pick['none']][q]); print(f'  true - none over seeds AND families [{lo:+.2f}, {hi:+.2f}]; by family {fam}')
        V[name[:2].strip('. ')] = verdict(d['none'], [d['same'][1], d['untrained'][1]], lo, ct, mg, ok, bh); V[name[:2].strip('. ') + ' practical'] = 'NO CLAIM (leak check failed)' if not ok else 'SUPPORTED' if dc[1] > 0 else 'REJECTED' if max(dc[2], bc) < 0 else 'NOT SHOWN'
        if q == 'acc': print('  the same with ten PRACTISED rules:', {n: round(float(A('A_asym', v, 'old').mean()), 1) for n, v in pick.items()} | {c: round(float(A('A_asym', c, 'old').mean()), 1) for c in CONV} | dict(oracle=round(float(A('A_asym', 'oracle', 'old').mean()), 1)))
        if q == 'match': print('  secondary, nearest is the partner / best one-to-one assignment, % (chance 1.6):', {n: (round(float(A('A_asym', pick[n], 'top1').mean()), 1), round(float(A('A_asym', pick[n], 'assign').mean()), 1)) for n in pick} | {cv: (round(float(A('A_asym', cv, 'top1').mean()), 1), round(float(A('A_asym', cv, 'assign').mean()), 1))})
    for q, name, mg in (('m', '2. TRANSITIVE COMPOSITION, matching: own twist\'s partner minus the other twist\'s partner', MB), ('a', '3b. RULE TRANSFER along the chain: accuracy under the own twist minus under the other twist', MC)):
        print('\n##', name); own = lambda L, c='chain': .5 * (B(c + '1', q + '_t1', L) - B(c + '1', q + '_t2', L) + B(c + '2', q + '_t2', L) - B(c + '2', q + '_t1', L))
        for L, lab in ((('12',), 'bridge itself, paired in training'), (('02', '13'), 'two steps, never paired'), (('03',), 'ENDPOINTS, three steps, never paired')): o_ = own(L); o = show(lab, o_); print(f'      levels: own {np.mean([B("chain1", q + "_t1", L), B("chain2", q + "_t2", L)]):.1f}  other {np.mean([B("chain1", q + "_t2", L), B("chain2", q + "_t1", L)]):.1f}  natural {np.mean([B("chain1", q + "_nat", L), B("chain2", q + "_nat", L)]):.1f}')
        L = ('03',); e1 = show('chain1 alone: twist 1 minus twist 2', B('chain1', q + '_t1', L) - B('chain1', q + '_t2', L)); e2 = show('chain2 alone: twist 2 minus twist 1', B('chain2', q + '_t2', L) - B('chain2', q + '_t1', L)); n1, n2 = B('chain1', q + '_t1', L) - B('chain1', q + '_nat', L), B('chain2', q + '_t2', L) - B('chain2', q + '_nat', L); nat = show('own minus natural partner (endpoints)', .5 * (n1 + n2)); nb = min(ci(n1)[1], ci(n2)[1]); lv = show('level of the own partner minus 50', .5 * (B('chain1', q + '_t1', L) + B('chain2', q + '_t2', L)) - 50); show('middle link only (mid): own minus other', own(L, 'mid')); md = show('chains minus middle-only networks', own(L) - own(L, 'mid'))
        cu = B('cut', q + '_t1', L) - B('cut', q + '_t2', L); show('no bridge (cut): twist 1 minus twist 2', cu); cu = ci(cu, .995); show('no bridge (cut): natural minus mean of twists', B('cut', q + '_nat', L) - .5 * (B('cut', q + '_t1', L) + B('cut', q + '_t2', L))); dr = show('positive control, all pairs trained (direct1)', B('direct1', q + '_t1', L) - B('direct1', q + '_t2', L)); k = name.split('.')[0]
        V[k] = composed(o, [e1[1], e2[1]], 50 + lv[1], md[1], dr, cu, mg); V[k + ' replaces the natural relation'] = f'not asked ({k} is not SUPPORTED)' if V[k] != 'SUPPORTED' else 'YES' if nb > 0 else 'NO' if nat[2] < 0 else 'NOT SHOWN'; print(f'  share of direct pairing reached at the endpoints: {o[0] / dr[0]:.2f}')
        if 'explicit1' in R['B', seeds[0]][0]['r']: ex = own(L, 'explicit'); print(f'      levels of the explicit chain: own {np.mean([B("explicit1", q + "_t1", L), B("explicit2", q + "_t2", L)]):.1f}'); show('conventional rival: explicit chain of fitted maps', ex); show('networks minus explicit chain', o_ - ex)
    print('\n## SIDE TEST (no verdict): the same families and instances, items from populations unlike the practised one')
    for q, name in (('match', 'matching'), ('acc', 'rule transfer')):
        best = lambda n: max((n, n + '_c'), key=lambda v: A('A_new', v, q).mean()); cv = max(CONV, key=lambda v: A('A_new', v, q).mean()); tr = A('A_new', 'true', q); print(' ', name, {n: round(float(A('A_new', n if n in ('true', 'ref') else best(n), q).mean()), 1) for n in NET} | {cv: round(float(A('A_new', cv, q).mean()), 1)}); show(f'true - {best("none")}', tr - A('A_new', best('none'), q)); show(f'true - best conventional ({cv})', tr - A('A_new', cv, q))
    print('\nVERDICTS'); [print(f'  {k}: {v}') for k, v in V.items()]; return V
if __name__ == '__main__': main([int(a) for a in sys.argv[1:]])
