"""After the review: |d| told exactly. Then two states +a, -a remain and the best plan is a barrier at +-B (closed form); its bill averaged over a."""
import numpy as np
WITHOUT = {1e-3: 19.674, 1e-5: 120.322, 1e-6: 275.604, 1e-7: 615.150}  # main.log
a = (np.arange(400000) + .5) / 400000
for c, w in WITHOUT.items():
    best = a / (2 * c); r = np.log1p(a) - np.log1p(-a)
    for B in range(1, 1500):
        err = 1 / (1 + np.exp(np.minimum(r * B, 700))); best = np.minimum(best, a * err / c + B * (1 - 2 * err) / a)
    print(f'c = {c:.0e}: bill {best.mean():8.3f} tries, saved {w - best.mean():7.3f} = {100 * (1 - best.mean() / w):.1f}% of {w}')
