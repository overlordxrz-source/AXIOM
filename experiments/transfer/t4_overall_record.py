"""T4. Direct test of a sentence in the 22 December transfer assessment: 'the winner of the present problem is mostly the wrong thing to keep'. T3's column 'best of all' is hindsight; here every pick uses earlier problems only.
Arms on the same later problems: slack among the present winners; best track record among the present winners; best track record among ALL 324, present problem ignored; the same with the present problem counted as one more record. New random numbers.
Forecast: fresh problems, stable world: overall record beats the best tied strategy in hindsight from 3 earlier problems on (.8). Changed versions of the present problem: overall record with 30 is NOT clearly better than slack (.55). World reversed: overall record is the worst arm (.7)."""
src = open('experiments/transfer/t3_retention.py').read(); exec(src[src.index('import numpy'):src.index('while len(res')].replace('default_rng(31415)', 'default_rng(27182)'))
import re; exec("r = np.random.default_rng(27182)"); res = {w: [] for w in 'abd'}
while len(res['a']) < 200:
    lam = lamb(TILT); W, L, LL = problem(lam); O = np.flatnonzero(L <= L.min() + E)
    if L.min() < E or len(O) < 8 or len(O) > 300: continue
    S = np.sort(np.round(LL[O], 9), 1)[:, ::-1]; slack = O[np.lexsort(S.T[::-1])[0]]; own = exc(L, W); near = np.stack([exc(l, w) for w, l, _ in (problem(lam * np.exp(r.uniform(-1, 1, n) * np.log(1.5))) for _ in range(60))])
    for w in 'abd':
        F = (near if w == 'a' else later[w][r.choice(400, 60, False)]).mean(0); P = PE[r.permutation(120)]; row = [F[O].mean(), F[slack], F[O].min()]
        for e in ES: t = P[:e].mean(0); u = (P[:e].sum(0) + own) / (e + 1); j = 1e-9 * r.random(324); row += [F[O[np.argmin((t + j)[O])]], F[np.argmin(t + j)], F[np.argmin(u + j)]]
        res[w].append(row)
out.clear(); h = lambda v: f'{v.mean():+.4f} [{v.mean() - 1.97 * v.std(ddof=1) / len(v) ** .5:+.4f}, {v.mean() + 1.97 * v.std(ddof=1) / len(v) ** .5:+.4f}]'
for w, t in (('a', 'changed versions of the present problem'), ('b', 'fresh problems, stable world'), ('d', 'fresh problems, world reversed')):
    R = np.array(res[w]); m = R.mean(0); say(f'{w}) {t}: random winner {m[0]:.3f}, slack {m[1]:.3f}, best winner in hindsight {m[2]:.3f}')
    for i, e in enumerate(ES): a, b, c = R[:, 3 + 3 * i], R[:, 4 + 3 * i], R[:, 5 + 3 * i]; say(f'   {e} earlier: record among winners {a.mean():.3f}, record among all {b.mean():.3f}, all incl. present problem {c.mean():.3f} || slack - record among all {h(R[:, 1] - b)}; hindsight winner - record among all {h(R[:, 2] - b)}')
open('results/TRANSFER/t4.txt', 'w').write('\n'.join(out) + '\n')
