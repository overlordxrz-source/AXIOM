"""Identifiability check, before any arm runs. See research/foundations/X12_IDENTIFIABILITY.md.
(a) Symmetric population, surface known up to one of 48 symmetries: ceiling = mean of max(p, 1-p), p = share of interpretations answering 'first'.
(b) c answered comparisons narrow the 48 down; exact Bayes with the survivors. One correspondence example: how many survive.
(c) Lopsided population: how often the unlabelled pool alone names the right symmetry, by the true density. (d) the same test where it must fail."""
import sys, numpy as np; sys.path.insert(0, 'experiments/x12'); from world import *
from scipy import stats
rng = np.random.default_rng(1200); ids, fam, mid, _ = E.rules(0, E.blind().RULES); K = len(ids)
def votes(a, d): return np.stack([E.kmany(ids, act(h, a)) < E.kmany(ids, act(h, d)) for h in H])          # [48, question, rule]
for w in WORLD:
    V = votes(WORLD[w](rng, 3000), WORLD[w](rng, 3000)); p = V.mean(0); cap = 100 * np.maximum(p, 1 - p).mean(0); opp = 100 * (V == V[0]).mean(1).min(0)
    print(f'{w}: share "first" over rules {V[0].mean(0).min():.2f} to {V[0].mean(0).max():.2f}; the most opposed interpretation agrees with the truth on {opp.mean():.1f}% of questions (range over rules {opp.min():.1f} to {opp.max():.1f})')
    print(f'   (a) ceiling if the 48 stay equally likely: {cap.mean():.1f}% (rules: {cap.min():.1f} to {cap.max():.1f})' + ('' if w == 'sym' else '   [does not bind here: the pool is informative]'))
V0 = None
for c in (1, 2, 4, 8, 16, 64):
    r = []
    for _ in range(60): W, V = votes(sym(rng, c), sym(rng, c)), votes(sym(rng, 200), sym(rng, 200)); ok = (W == W[0]).all(1); p = (ok[:, None] * V).sum(0) / ok.sum(0); r.append(np.where(p == .5, .5, (p > .5) == V[0]).mean())
    print(f'(b) symmetric, surface known up to a symmetry, {c:2d} answers: ceiling {100 * np.mean(r):.1f}%')
x = sym(rng, 5000); print('(b) one correspondence example leaves', np.mean([np.abs(act(h, x) - x).max(1) < .01 for h in H], 0).sum().item() if False else np.mean(sum((np.abs(act(h, x) - x).max(1) < .01).astype(float) for h in H)).round(3), 'of 48 interpretations, if attributes are read to within .01')
def ld(x): z = np.clip((x - .05) / .9, 1e-6, 1 - 1e-6); B = stats.beta; return B.logpdf(z[:, 0], 1, 3.5) + B.logpdf(z[:, 1], 6, 2) + np.log(.7 * B.pdf(z[:, 2], 8, 22) + .3 * B.pdf(z[:, 2], 30, 5))
def name(x): return int(np.argmax([ld(act(h, x)).sum() for h in H])) == 0
for n in (4, 8, 16, 32, 64, 128): print(f'(c) lopsided, {n:3d} unlabelled items name the right symmetry in {100 * np.mean([name(asym(rng, n)) for _ in range(400)]):.1f}% of 400 draws')
print(f'(d) symmetric, 128 items: {100 * np.mean([name(act(H[rng.integers(48)], sym(rng, 128))) for _ in range(400)]):.1f}% (chance 2.1%)')
