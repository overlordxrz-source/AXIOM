"""X10 scorer, written before any counted outcome. Unit of inference: seed (t 95% half width over seeds). Scored network arm:
'<net>+raw' (learned representation beside the raw readings, same fixed learner). Conventional control in a cell: the best of raw,
kernel, kernel_wide, pca_expert BY THAT CELL'S MEAN, which favours the control."""
import sys, json, numpy as np
from scipy import stats
sys.path.insert(0, 'experiments/x9'); import repr_pilot as P
NEAR = ('pandora', 'improvement_per_cost', 'patch_rate', 'real_option', 'meld')   # >= 95% agreement with a grammar form (results/X10/copy_check.txt, before any outcome): not 'unfamiliar'
CONV = ('raw', 'kernel', 'kernel_wide', 'pca_expert'); LV = ('familiar', 'middle', 'unfamiliar')
def load(files):
    R = []
    for f in files:
        z = np.load(f); d = {k: z[k] for k in z.files}; d['names'] = [str(n) for n in d['names']]; M, Y = d['M'], d['Y'][:, None]; d['ok'] = np.where(M == 0, .5, (M > 0) == Y); d['meta'] = json.loads(str(d['meta'])); nr = np.array([n in NEAR for n in d['meta']['rules']]); d['S'] = np.array([('near' if s == 'unfamiliar' and nr[i] else s) for s, i in zip(d['S'], d['i'])]); R.append(d)
    return R
def hw(v): v = np.asarray(v, float); return stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / len(v) ** .5 if len(v) > 1 else float('nan')
def show(t, v, q=None): print(f'  {t:52s}{np.mean(v):+6.2f} +- {hw(v):.2f}  seeds>0: {int(np.sum(np.array(v) > 0))}/{len(v)}  {np.round(v, 1)}')
def main(files, primary=True):
    R = load(files); names = R[0]['names']; acc = lambda s, f, c, n: np.array([100 * d['ok'][(d['S'] == s) & (d['F'] == f) & (d['c'] == c)][:, names.index(n)].mean() for d in R])
    best = lambda s, f, c: max(CONV, key=lambda n: acc(s, f, c, n).mean())
    for d in R: print('seed', d['meta']['seed'], 'few =', d['meta']['few'], d['meta']['cost'])
    print('blind rules, best agreement with any grammar rule:', dict(zip(R[0]['meta']['rules'], R[0]['meta']['rule_agreement'])))
    for c in (4, 16, 64):
        print(f'\n##### accuracy, {c} answers (structure/format)'); cells = [(s, f) for s in LV + (('near',) if any((d['S'] == 'near').any() for d in R) else ()) for f in LV]; print(' ' * 18 + ''.join(f'{s[:3]}/{f[:3]:<6s}' for s, f in cells))
        for n in names: print(f'{n:18s}' + ''.join(f'{acc(s, f, c, n).mean():7.1f}   ' for s, f in cells))
    G = {}
    for c in (4, 16, 64):
        print(f'\n##### gains, {c} answers')
        for s in LV:
            for f in LV:
                b = best(s, f, c); N = acc(s, f, c, 'many4+raw'); print(f' {s} structure, {f} format (best conventional: {b})' + ('' if 'middle' in (s, f) else '   <- PRIMARY CELL'))
                g = G[s, f, c] = dict(conv=N - acc(s, f, c, b), mem=N - acc(s, f, c, 'mem_many'), told=N - acc(s, f, c, 'mem_many_told'), comp4=N - acc(s, f, c, 'few4+raw'), comp1=acc(s, f, c, 'many1+raw') - acc(s, f, c, 'few1+raw'), expo=N - acc(s, f, c, 'few1+raw'), ctx=acc(s, f, c, 'many4') - acc(s, f, c, 'many4_wrongctx'), unt=acc(s, f, c, 'untrained+raw') - acc(s, f, c, 'raw'))
                for k, t in dict(conv='network - best conventional', mem='network - memory, equal experience', told='network - memory, told', comp4='many - few kinds, fixed compute (4N steps)', comp1='many - few kinds, fixed compute (N steps)', expo='many - few kinds, fixed exposure (4N vs N)', ctx='right - wrong format context (phi alone)', unt='untrained+raw - raw').items(): show(t, g[k])
    def feats(M, use): v = M[:, [names.index(u) for u in use]].astype(float); return np.moveaxis(v / (np.sqrt((v ** 2).mean(-1, keepdims=True)) + 1e-9), 1, -1)
    def lr(x, y): x = x.reshape(-1, x.shape[-1]); return P.fit(x, 0 * x, y.reshape(-1).astype(float), 1.)
    base = ['raw', 'kernel_wide', 'pca_expert', 'mem_many']; print('\n##### complementary knowledge: gain from adding an arm to the fusion raw + kernel_wide + pca_expert + mem_many (weights cross-fitted over rules within the cell)'); Fz = {}
    for c in (4, 16, 64):
        for s in LV:
            for f in LV:
                if 'middle' in (s, f): continue
                o = {}
                for d in R:
                    m = (d['S'] == s) & (d['F'] == f) & (d['c'] == c); Y, h = d['Y'][m], np.unique(d['i'][m], return_inverse=True)[1] % 2
                    def fused(use): V = feats(d['M'][m], use); r = [(((V[h == k] @ lr(V[h != k], Y[h != k])) > 0) == Y[h == k]).mean() for k in (0, 1)]; return 100 * np.mean(r)
                    b = fused(base); o.setdefault('base', []).append(b)
                    for e in ('many4', 'untrained', 'mem_many_told', 'told_x'): o.setdefault(e, []).append(fused(base + [e]) - b)
                    w, n = d['ok'][m][:, names.index(best(s, f, c))] < .5, d['ok'][m]; o.setdefault('rescue net', []).append(100 * n[:, names.index('many4')][w].mean()); o.setdefault('rescue untrained', []).append(100 * n[:, names.index('untrained')][w].mean())
                Fz[s, f, c] = o; print(f' {s}/{f}, {c} answers: base {np.mean(o["base"]):.1f}; of the best conventional arm\'s errors the network gets {np.mean(o["rescue net"]):.0f}% right (untrained {np.mean(o["rescue untrained"]):.0f}%)')
                for e in ('many4', 'untrained', 'mem_many_told', 'told_x'): show('adding ' + e, o[e])
    if not primary: return
    F, U, n5 = 'familiar', 'unfamiliar', lambda v, t: bool(np.mean(v) >= t and np.sum(v > 0) >= len(v) - 1); g = lambda s, f: G[s, f, 16]; E = dict(
        P1=(n5(g(F, F)['conv'], 2), .70), P2=(n5(g(F, U)['conv'], 1), .35), P3=(n5(g(U, F)['conv'], 1), .40), P4=(n5(g(U, U)['conv'], 1), .20), P5=(np.mean(g(F, F)['mem']) < 0, .85), P6=(np.mean(g(F, U)['mem']) > 0, .90),
        P7=(n5((g(F, U)['comp4'] + g(U, U)['comp4']) / 2, 1), .45), P8=(n5((g(F, U)['expo'] + g(U, U)['expo']) / 2, 1), .50), P9=(n5(np.array(Fz[U, U, 16]['many4']), .5), .20), P10=(np.mean(g(F, U)['conv']) < np.mean(g(U, F)['conv']), .65), P11=(n5(g(F, F)['ctx'], 3), .60), P12=(all(np.mean(g(s, f)['unt']) <= 1 for s in (F, U) for f in (F, U)), .85))
    print(); [print(k, bool(x), f'(p={p})') for k, (x, p) in E.items()]; print('Brier', round(float(np.mean([(p - x) ** 2 for x, p in E.values()])), 3))
if __name__ == '__main__': main([a for a in sys.argv[1:] if a != '--replication'], '--replication' not in sys.argv)
