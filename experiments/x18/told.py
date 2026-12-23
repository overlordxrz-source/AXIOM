"""X18, post hoc: was the positive control passable at all? The recogniser is TOLD the share of bad neighbours (truth, not a signal). Also weaker shrinkage, and best shares in hindsight for bad and other problems separately."""
import sys; sys.path.insert(0, 'experiments/x18'); import score; from score import *
kind, pre = sys.argv[1], sys.argv[2]; rec = 'results/X18/record.npz'; out = []; say = lambda s: (out.append(s), print(s, flush=True)); C, B = Data(rec, pre, 'clean'), Data(rec, pre, kind); tc, tb = track(C), track(B); K = ('all', 'family', 'recent'); f0 = score.fit
B.Z = np.c_[B.Z, B.badw]; s = np.array([((B.fam[:t // 500 * 500] != B.fam[t]).sum() >= 1000) for t in range(B.n)]); bc = min(C.bill(tc[k])[s].mean() for k in K); Tb = min((B.bill(tb[k]) for k in K), key=lambda b: b[s].mean()); harm = Tb[s].mean() - bc; say(f'{kind}: harm to the best track record {harm:+.3f} doublings on {s.sum()} problems')
for lam in (.02, .001):
    score.fit = lambda d, i, w, Z, lam=lam: f0(d, i, w, Z, lam)
    for nm, start in (('from the running score', tb['start']), ('from the best shares on all earlier problems', tb['all'])):
        for cn, cols in (('told the truth only', [17]), ('17 signals', TIER['c'])):
            w, u = recog(B, start, cols, 'other'); g = Tb - B.bill(w); lo, hi = boot(g[s], B.file[s]); say(f'shrinkage {lam}, {nm}, {cn}: gain {g[s].mean():+.3f} [{lo:+.3f}, {hi:+.3f}] = {g[s].mean() / harm:+.0%} of the harm')
m, q = s & (B.badw > .5), s & (B.badw <= .5); h = B.G[m].mean(0).min() * m.sum() + B.G[q].mean(0).min() * q.sum(); say(f'hindsight, told the truth, one set of shares for bad and one for other problems: gain {Tb[s].mean() - h / s.sum():+.3f} = {(Tb[s].mean() - h / s.sum()) / harm:+.0%} of the harm; shares {np.round(GR[B.G[m].mean(0).argmin()], 2)} and {np.round(GR[B.G[q].mean(0).argmin()], 2)}')
open(f'results/X18/told_{kind}.txt', 'w').write('\n'.join(out) + '\n')
