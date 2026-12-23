"""X18 question 4, missing cell: running mixture WITHOUT relationships on the last third, by the same three track records (best of them), with intervals for each step."""
import sys; sys.path.insert(0, 'experiments/x18'); import score; from score import *
rec = 'results/X18/record.npz'; pre = sys.argv[1]; out = []; say = lambda s: (out.append(s), print(s, flush=True)); d = Data(rec, pre, 'clean'); late = np.arange(d.n) >= 2 * d.n // 3; K = ('all', 'family', 'recent'); res = {}
keep = GR[:, 2] < FL / (1 + 3 * FL) + 1e-9; G0 = score.GR; d0 = Data(rec, pre, 'clean'); d0.G = d0.G[:, keep]; score.GR = G0[keep]; t0 = track(d0); res['none'] = {k: d0.bill(t0[k]) for k in K}; score.GR = G0
for w in ('q16', 'q4', 'clean'): e = Data(rec, pre, w); t = track(e); res[w] = {k: e.bill(t[k]) for k in K}
nm = dict(none='no relationships', q16='1/16', q4='1/4', clean='all'); best = {w: min(K, key=lambda k: r[k][late].mean()) for w, r in res.items()}; prev = None
for w in ('none', 'q16', 'q4', 'clean'):
    b = res[w][best[w]]; line = f'{nm[w]}: ' + ', '.join(f'{k} {2 ** res[w][k][late].mean():.0f}' for k in K) + f'; best {best[w]}'
    if prev is not None: g = prev - b; lo, hi = boot(g[late], d.file[late]); line += f'; step before minus this {g[late].mean():+.3f} doublings [{lo:+.3f}, {hi:+.3f}]'
    say(line); prev = b
say(f'(relationships cost nothing extra here except a floor share of {FL / (1 + 3 * FL):.3f} left with L in the arm without them)'); open('results/X18/zero.txt', 'w').write('\n'.join(out) + '\n')
