"""gate_r_read.py RESULTS OUT"""
import sys, collections as C, numpy as np
R = np.load('results/X18/record.npz'); w = C.defaultdict(lambda: C.defaultdict(int)); e = C.defaultdict(C.Counter); ms = C.Counter(); n = C.Counter(); out = []; say = lambda s: (out.append(s), print(s))
for l in open(sys.argv[1]): a, r, t = l.split('\t'); i, arm, k, g = a.split(':'); w[int(i)][arm] |= r == '1'; e[arm][g] += r == '1'; ms[arm] += int(t); n[arm] += 1
I = sorted(w); A = {a: np.array([w[i][a] for i in I]) * 1. for a in 'ARFW'}; f = np.unique(R['mod'][I], return_inverse=True)[1]; m = f.max() + 1; B = np.random.default_rng(0).integers(0, m, (4000, m)); bs = lambda x: np.bincount(f, x, m)[B].sum(1)
say(f'{len(I)} problems from {m} files'); [say(f'{a}: closed {A[a].sum():.0f} ({A[a].mean():.1%}); by finisher {dict(e[a])}; {ms[a] / len(I) / 1000:.1f} s per problem') for a in 'ARFW']
q = bs(A['R']) / np.maximum(bs(A['A']), .5); say(f'R/A = {A["R"].sum() / max(A["A"].sum(), 1):.2f} [{np.percentile(q, 2.5):.2f}, {np.percentile(q, 97.5):.2f}]')
for a, b in (('R', 'W'), ('R', 'F'), ('R', 'A'), ('F', 'A')): d = bs(A[a] - A[b]); say(f'{a} minus {b}: {(A[a] - A[b]).sum():+.0f} [{np.percentile(d, 2.5):+.0f}, {np.percentile(d, 97.5):+.0f}]')
say(f'closed by R and not by A: {((A["R"] > 0) & (A["A"] == 0)).sum()}; by A and not by R: {((A["A"] > 0) & (A["R"] == 0)).sum()}; by F and not by A: {((A["F"] > 0) & (A["A"] == 0)).sum()}; by R and neither A nor F: {((A["R"] > 0) & (A["A"] + A["F"] == 0)).sum()}')
open(sys.argv[2], 'w').write('\n'.join(out) + '\n') if len(sys.argv) > 2 else None
