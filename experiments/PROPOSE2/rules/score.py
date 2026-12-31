"""Bills of the simple rules, averaged over k shuffles per world (shuffle 0 is the one of clean.bill)."""
import sys; from simple import *
def one(a):
    s, k = a; w = Clean(s); out = []; ALL = {'random within size': RULES['random within size'], 'one line (PROPOSE1)': RULES['one line (PROPOSE1)'], **FOUND}
    for n, f in ALL.items():
        row = []
        for q in range(k):
            if q == 0: row.append(bill(w, f)); continue
            w.reset(); sort_terms(w, f(w, np.random.default_rng([5, s, q])), .95); row.append(w.bill if w.known() >= .95 - 1e-9 else np.inf)
        out.append(row)
    return out
def run(ALL, seeds, k):
    with Pool(6) as P: B = np.array(P.map(one, [(s, k) for s in seeds], 1), float)
    names = list(ALL); np.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'results', 'PROPOSE2', 'rules', f'bills_{seeds[0]}_{seeds[-1]}.npy'), B); print('seeds', seeds[0], 'to', seeds[-1], 'shuffles', k); report(names, B)
def report(names, B):
    M = B.mean(2); r = np.random.default_rng(0).integers(0, len(M), (4000, len(M)))
    for i, n in enumerate(names):
        d = M[r, i].sum(1) / M[r, 0].sum(1); per = B[:, i].sum(0) / M[:, 0].sum()
        print(f'{n:<40} {M[:, i].sum() / 1e6:6.3f} million = {M[:, i].sum() / M[:, 0].sum():.3f} [{np.quantile(d, .025):.3f}, {np.quantile(d, .975):.3f}] of random; typical world {np.exp(np.log(M[:, i] / M[:, 0]).mean()):.3f}; single shuffles {per.min():.3f} to {per.max():.3f}; cheaper in {(M[:, i] < M[:, 0]).mean():.2f}', flush=True)
if __name__ == '__main__': run({'random within size': 0, 'one line (PROPOSE1)': 0, **FOUND}, range(int(sys.argv[1]), min(120, int(sys.argv[2]))), int(sys.argv[3]))
