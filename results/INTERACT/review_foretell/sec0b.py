"""Pair (paid 1, follow labels, check on unsure if r <= 6, else coin) against the best ONE-free-label strategy that knows the population:
worst over populations of [single-label cost - pair cost], against G(r)."""
import numpy as np, itertools
pts = np.array([(a, b) for a in range(13) for b in range(13) if a + b <= 12], float)
I = np.array(list(itertools.product(range(len(pts)), repeat=3))); AL = pts[I][:, :, 0]; BE = pts[I][:, :, 1]
G = lambda r: min(2, r) - min(6, r) / 3 - 1
for r in (1.5, 1.75, 2, 2.25, 2.5, 2.75, 3, 3.5):
    one = np.minimum(np.minimum(2 + AL / 3, 2 + BE / 3), r).mean(1)
    pair = 1 + (r if r <= 6 else None) * 3 / 9
    print(f"r = {r}: worst (best single-label cost - pair cost) = {(one - pair).min():.4f}; G(r) = {G(r):.4f}")
