"""P4. P2(4) missed: with only 3 or 6 of 35 target lists seen, choosing a stored policy by the conflict table (least inversion) beat trying the policies on those lists (.264 against .293; .206 against .248). Is that the table, or a weak rival?
P2's trial arm broke ties at random and ignored how good each stored policy is in general. Fresh seeds, 400 targets, 40 stored tasks. Targets: all lists, or a random part of them (the unseen ones then include impossible lists).
Arms: general = best average loss over the OTHER stored tasks, no target data; trial+general = loss on the seen lists, ties by 'general'; inversion; inversion+general (ties); table re-dealt = inversion computed with another stored task's table (control: breaks the link); trial+inversion = sum of the two losses; weights = position weights read off the seen losses, taken as known, then the stored task with the nearest weights (a plain parameter match).
Forecast: 'trial+general' at least as good as inversion at 6 and more lists (.7) but not at 3 (.5); the re-dealt table is no better than random (.8); 'trial+inversion' best or tied from 6 on (.5); inversion beats 'general' at 6 lists by an interval above 0 (.6); weights at least as good as inversion (.6)."""
import numpy as np, sys, contextlib, io, re
src = open('experiments/pairs/p2_transfer.py').read(); i = src.index('import numpy'); j = src.index('n, g = 4, 4; w1 = 0'); exec(src[i:j]); r = np.random.default_rng(777); n, g = 4, 4
nw = lambda: r.exponential(size=n) + .05
def mk(share, lam): G = grid(n, g); k = max(8, int(share * len(G))); return task(G[np.sort(r.choice(len(G), k, False))], g, lam)
LL = [nw() for _ in range(40)]; lib = [mk(r.uniform(.3, 1), l) for l in LL]; LT = [table(T, g)[0] for T in lib]; LP = [solve(T, g)[1:] for T in lib]
gen = np.array([np.mean([value(T, *p) / T[2].max() for k, T in enumerate(lib) if k != j]) for j, p in enumerate(LP)]); per = r.permutation(40); ln = [l / l.sum() for l in LL]
names = ['general', 'trial', 'trial+general', 'inversion', 'inversion+general', 'table re-dealt', 'trial+inversion', 'weights', 'random']
for kind in ('all lists', 'part of the lists'):
    R = {m: [] for m in (3, 6, 12)}
    for _ in range(400):
        lam = nw(); B = mk(1. if kind == 'all lists' else r.uniform(.4, .9), lam); opt = solve(B, g)[0]; sc = B[2].max(); ex = np.array([(value(B, *p) - opt) / sc for p in LP]); W0 = lam / lam.sum(); dist = np.array([abs(l - W0).sum() for l in ln])
        for m in R:
            k = r.choice(len(B[0]), min(m, len(B[0])), False); S = (B[0][k], B[1][k], B[2][np.ix_(k, k)]); Wt, rt = table(S, g); tr = np.array([value(S, *p) for p in LP]); iv = np.array([inversion(Wa, Wt, rt) for Wa in LT])
            best = lambda *keys: ex[min(range(40), key=lambda z: tuple(round(float(a[z]), 10) for a in keys))]; tie = lambda v: ex[v <= v.min() + 1e-10].mean()
            R[m].append([best(gen), tie(tr), best(tr, gen), tie(iv), best(iv, gen), tie(iv[per]), best(tr + iv, gen), best(dist), ex.mean()])
    for m in R:
        a = np.array(R[m]); d = a[:, 2] - a[:, 3]; e = a[:, 0] - a[:, 3]; h = lambda v: f'{v.mean():+.4f} [{v.mean() - 1.96 * v.std() / 20:+.4f}, {v.mean() + 1.96 * v.std() / 20:+.4f}]'
        say(f'{kind}, {m:2d} seen: ' + ' | '.join(f'{x} {v:.3f}' for x, v in zip(names, a.mean(0)))); say(f'    trial+general minus inversion {h(d)} ; general minus inversion {h(e)} ; trial+general minus trial+inversion {h(a[:, 2] - a[:, 6])}')
open('results/PAIRS/p4.txt', 'w').write('\n'.join(out) + '\n')
