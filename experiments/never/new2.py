"""Was the control of new1.py of equal size? Products of blind partners against products of stored automata WITH THE SAME NUMBER OF CLASSES (24 December 2026). new2.py scratch/never/count2/count2_5_1.npz"""
import sys, io, contextlib, numpy as np, collections
with contextlib.redirect_stdout(io.StringIO()): sys.path.insert(0, 'experiments/never'); exec(open('experiments/never/new1.py').read().split("for name, L_ in (")[0])
siz = lambda P: collections.Counter(len(p) // 2 for p in P); want = siz(Pr); pool = collections.defaultdict(set); B1 = products(blind()); say('median classes: products of stored', np.median([len(p) // 2 for p in Pr]), '| of blind partners', np.median([len(p) // 2 for p in B1]))
for _ in range(60):
    for p in products(blind()): pool[len(p) // 2].add(p)
say('blind products to draw from, by classes', {k: len(v) for k, v in sorted(pool.items())}); mb = br[new]; a = many(H[new], Pr); say(f'products of stored: {a.any(1).mean():.3f} of {len(new)}')
D = []
for t in range(8):
    M = [q for k, c_ in want.items() for q in [sorted(pool[k])[i] for i in rng.permutation(len(pool[k]))[:c_]]]; o = many(H[new], M).any(1); D.append(o); say(f'blind products of the same sizes, draw {t + 1}: {len(M)} automata, {o.mean():.3f}') if t < 3 else 0
d = a.any(1) - np.mean(D, 0); us = [np.where(mb == b)[0] for b in np.unique(mb)]; w = np.random.default_rng(0); q = [d[np.concatenate([us[i] for i in w.integers(0, len(us), len(us))])].mean() for _ in range(4000)]; say(f'mean of 8 draws {np.mean(D):.3f}; stored minus blind per 100: {100 * d.mean():+.1f} [{100 * np.percentile(q, 2.5):.1f}, {100 * np.percentile(q, 97.5):.1f}]')
