"""Prediction #28 (exploratory): five states, whole branches. Ten automata chosen greedily on one half of the branches: what share of the other half's machines, among those that some automaton with at most 4 classes proves?"""
import sys, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N
z = np.load(sys.argv[1]); H, br, need = z['m'], z['branch'], z['need']; u = np.random.default_rng(3).permutation(np.unique(br)); tr = np.isin(br, u[:len(u) // 2]); rng = np.random.default_rng(4)
a = rng.permutation(np.where(tr & (need <= 4))[0])[:3000]; b = rng.permutation(np.where(~tr & (need <= 4))[0])[:3000]; D = {k: N.automata(k) for k in (1, 2, 3, 4)}; print('automata', {k: len(v) for k, v in D.items()})
def ok(I): return np.concatenate([N.check(H[I], D[k], s)[0].astype(bool) for k in D for s in (0, 1)], 1)
A, B = ok(a), ok(b); left = np.ones(len(a), bool); pick = []
for _ in range(10): j = int(A[left].sum(0).argmax()); pick.append(j); left &= ~A[:, j]
print(f'training machines covered by ten: {1 - left.mean():.3f}; other half: {B[:, pick].any(1).mean():.3f} of {len(b)} (all proved by some automaton with at most 4 classes: {B.any(1).mean():.3f})')
for q in (1, 2, 3, 4): m = need[b] == q; print(f'   needs {q}: {B[m][:, pick].any(1).mean():.3f} of {m.sum()}')
