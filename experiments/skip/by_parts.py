"""Half links as raw material: checks needed for ONE part that can be checked by itself.  K sorts, shelf of m topics by lot, a finder that puts the true sort before a wrong one with chance a (pairwise).
Rival: no shelf, try the K sorts one after another.  Formula, and the same by lot as a control.   python3 by_parts.py"""
import numpy as np; g = np.random.default_rng(1)
def play(K, m, a, n=20000):
    """scores: true sort N(s,1), wrong N(0,1), s fixed by a; sorts on the shelf first in order of score, the rest by lot"""
    from statistics import NormalDist; s = NormalDist().inv_cdf(a)*2**.5; on = np.zeros((n, K), bool); on[np.arange(n)[:, None], g.integers(0, K, (n, m))] = True; z = g.normal(size=(n, K)); z[:, 0] += s; z = np.where(on, z, -99 + g.random((n, K))); return on[:, 0].mean(), 1 + (z[:, 1:] > z[:, :1]).sum(1).mean()
def exact(K, m, a):
    """rivals before the true sort: each other sort is on the shelf (or not) by lot; both on: 1 - a; only the other: 1; only the true one: 0; neither: 1/2"""
    q = 1 - 1/K; no1 = q**m; no2 = (1 - 2/K)**m; both, other, neither = 1 - 2*no1 + no2, no1 - no2, no2; return 1 - no1, 1 + (K - 1)*(both*(1 - a) + other + neither/2)
print("   K    m   part on shelf  all of 3   whole of 3 |  checks for one part: no shelf  finder .5   .69   .92    1.0   (in brackets: by lot)")
for K, m in ((20, 10), (20, 100), (100, 10), (100, 100), (100, 400), (1000, 100), (1000, 1000)):
    h = exact(K, m, .5)[0]; print(f"{K:4d} {m:5d}   {h:8.2f}      {h**3:8.3f}   {1 - (1 - K**-3.)**m:8.5f}  | {(K + 1)/2:20.1f}      " + "  ".join(f"{exact(K, m, a)[1]:.1f}" + (f" ({play(K, m, a)[1]:.1f})" if K < 1000 and a < 1 else "") for a in (.5, .69, .92, 1)))
