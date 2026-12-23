"""Intervals for the noticing rule of OWN5 (both outcomes known, last 30), files resampled; exploratory. The rule needs both bundles tried on earlier problems, so its fair rival is one bundle of twice the size."""
import numpy as np
R = np.load('results/X18/record.npz')
for g in ('sequences', 'maps'):
    Z = np.load(f'results/LOOP3/own5_{g}_64.npz'); q = Z['q']; N, L = Z['none'] * 1., Z['links'] * 1.; f = np.unique(R['mod'][q], return_inverse=True)[1]; m = f.max() + 1; I = np.random.default_rng(1).integers(0, m, (4000, m)); c = np.r_[0, np.cumsum(L - N)]
    pick = np.array([c[t] - c[max(0, t - 30)] > 0 for t in range(len(q))]); got = np.where(pick, L, N)
    for nm, e in (('rule - none', got - N), ('rule - links', got - L)): v = np.bincount(f, e, m)[I].sum(1); print(f'{g}: closed {got.sum():.0f}; {nm} {e.sum():+.0f} [{np.percentile(v, 2.5):+.0f}, {np.percentile(v, 97.5):+.0f}]')
    a, b = (L - N)[pick].sum(), (L - N)[~pick].sum(); print(f'   links - none where the rule says links: {a:+.0f} on {pick.sum()}; where it says none: {b:+.0f} on {(~pick).sum()}')
