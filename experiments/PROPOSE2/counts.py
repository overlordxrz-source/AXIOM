"""PROPOSE2, after the gate, practice worlds only: what are the success counts worth, the one thing in the simple rules that is learned inside a world?"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rules'))
from simple3 import *
F = {'rule 1': best(['pattern']), 'rule 1 without success counts': best([]), 'rule 3': FOUND3['halves, operations, drawers + dry spell'], 'rule 3 without success counts and dry spell': best([], True, None, .2), 'rule 3 without success counts': best([], True, (20, 2), .2)}
def one_k(s): w = Mended(s); return [bill_m(w, f) for f in F.values()]
if __name__ == '__main__':
    with Pool(6) as P: B = np.array(P.map(one_k, range(120), 1), float)
    r = np.random.default_rng(0).integers(0, 120, (4000, 120))
    for i, k in enumerate(F): j = 0 if i < 2 else 2; d = B[r, i].sum(1) / B[r, j].sum(1); print(f'{k:<46} {B[:, i].sum() / B[:, j].sum():.3f} [{np.quantile(d, .025):.3f}, {np.quantile(d, .975):.3f}] of {list(F)[j]}')
