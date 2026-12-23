"""X18 questions 0 and 3: does the recogniser notice a memory that is noisy (0) or coherent but wrong (3)? badmem.py noise|coh PLACES_PREFIX"""
import sys, os; sys.argv = [sys.argv[0]] + sys.argv[1:]; sys.path.insert(0, 'experiments/x18'); from score import *
kind, pre = sys.argv[1], sys.argv[2]; rec = 'results/X18/record.npz'; out = []; say = lambda s: (out.append(s), print(s, flush=True))
C, B = Data(rec, pre, 'clean'), Data(rec, pre, kind); tc, tb = track(C), track(B); K = ('all', 'family', 'recent'); r = {}
for name, Z in (('real signals', None), ('signals exchanged in family', shuffle(B, 'family'))):
    w, u = recog(B, tb['start'], TIER['c'], 'other', Z=Z); r[name] = (B.bill(w), w, u)
s = r['real signals'][2]; bc = min((C.bill(tc[k])[s].mean() for k in K)); Tb = min((B.bill(tb[k]) for k in K), key=lambda b: b[s].mean()); harm = Tb[s].mean() - bc
say(f'{kind}: {s.sum()} problems; bad links cost the best track record {harm:+.3f} doublings ({2 ** harm - 1:+.1%}); L alone: clean {2 ** C.G[:, 0:1].shape[0] * 0 + 2 ** np.maximum.reduceat(C.P[:, 2], C.ptr[:-1])[s].mean():.1f}, bad {2 ** np.maximum.reduceat(B.P[:, 2], B.ptr[:-1])[s].mean():.1f} tries (typical)')
for k, (b, w, u) in r.items():
    g = Tb - b; lo, hi = boot(g[s], B.file[s]); m = s & (B.badw > .5); q = s & (B.badw < .5); say(f'{k}: gain {g[s].mean():+.3f} [{lo:+.3f}, {hi:+.3f}] = {g[s].mean() / harm:+.0%} of the cost; on problems with mostly bad neighbours {g[m].mean():+.3f} (n={m.sum()}), others {g[q].mean():+.3f}; share given to L: bad {w[m, 2].mean():.3f}, others {w[q, 2].mean():.3f} (track record {tb["start"][m, 2].mean():.3f}, {tb["start"][q, 2].mean():.3f})')
wc, uc = recog(C, tc['start'], TIER['c'], 'other'); gc = min((C.bill(tc[k]) for k in K), key=lambda b: b[s].mean())[s].mean() - C.bill(wc)[s].mean(); say(f'for comparison, gain of the recogniser with clean memory: {gc:+.3f}; so {r["real signals"][0][s].mean() * -1 + Tb[s].mean() - gc:+.3f} is specific to the bad memory')
open(f'results/X18/badmem_{kind}.txt', 'w').write('\n'.join(out) + '\n')
