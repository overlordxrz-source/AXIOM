"""X18, post hoc check of a claim in the reading: does the running score give L less trust BECAUSE the memory is bad? Same problems, clean against bad memory."""
import sys; sys.path.insert(0, 'experiments/x18'); from score import *
rec = 'results/X18/record.npz'; pre = sys.argv[1]; out = []; say = lambda s: (out.append(s), print(s, flush=True)); C = Data(rec, pre, 'clean'); tc = track(C); s = np.arange(C.n) >= 2000
for kind in ('noise', 'coh'):
    B = Data(rec, pre, kind); tb = track(B); m, q = s & (B.badw > .5), s & (B.badw < .5)
    say(f'{kind}: problems with mostly bad neighbours {m.sum()}, others {q.sum()}; families among the bad {np.bincount(B.fam[m], minlength=3) / m.sum()}, others {np.bincount(B.fam[q], minlength=3) / q.sum()}')
    for k in ('recent', 'family', 'all', 'start'):
        a, b = tc[k][:, 2], tb[k][:, 2]; dm, dq = (b - a)[m], (b - a)[q]; lo, hi = boot((b - a)[m], C.file[m]); lo2, hi2 = boot((b - a)[q], C.file[q])
        say(f'   {k:7s} share of L: bad problems, clean memory {a[m].mean():.3f} -> bad memory {b[m].mean():.3f} (change {dm.mean():+.3f} [{lo:+.3f}, {hi:+.3f}]); others {a[q].mean():.3f} -> {b[q].mean():.3f} (change {dq.mean():+.3f} [{lo2:+.3f}, {hi2:+.3f}])')
    fx = GR[C.G[s].mean(0).argmin()]; f = np.tile(fx, (C.n, 1)); say(f'   cost of the bad links on the bad problems: with shares fixed at {np.round(fx, 2)} {(B.bill(f) - C.bill(f))[m].mean():+.3f} doublings, with the running score {(B.bill(tb["recent"]) - C.bill(tc["recent"]))[m].mean():+.3f}')
open('results/X18/noticed.txt', 'w').write('\n'.join(out) + '\n')
