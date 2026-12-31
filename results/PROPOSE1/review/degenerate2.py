"""By number of made operations that ignore an input (projection, or a function of one input), in the deciding worlds; billed as thinking occurs; ranges draw lives again. And: how many foreign operations used in the lives are tables the first family also makes."""
from degenerate import *
def ops(seed):
    r = np.random.default_rng(seed); met = set(); out = []
    for i in range(25):
        w = Made(r, met, formula if i < 20 else foreign); m = round(w.N ** (1 / 3)); at = {tuple(v): j for j, v in enumerate(w.V[:3].T.tolist())}
        out.append([(m, np.array([[w.V[TAB[o, 0, 1], at[a, b, 0]] for b in range(m)] for a in range(m)]).astype(int)) for o in range(3)])
    return out
if __name__ == '__main__':
    with Pool(6) as P: O = P.map(ops, range(500, 520), 1)
    D = np.array([[sum(cls_(t) in ('projection', 'depends on one input') for _, t in w) for w in l] for l in O]); z = np.load('deciding_life2.npz'); A = list(z['arms']); Z = z['Z'][:, :, :, 9]; q = np.load('deciding_rules.npz'); N = list(q['names'])
    X = Z[:, :, A.index('kinds as was')]; old = Z[:, :, 0]; rule = Z[:, :, A.index('rule')]; avg = np.exp(np.log(q['Z'][:, :, [N.index(f'random@{i}') for i in (1, 2, 3, 4, 6, 7, 8)], 3]).mean(2)); B = np.random.default_rng(3).integers(0, 20, (4000, 20))
    def g(v, m): a, n = (v * m).sum(1), m.sum(1); r = a[B].sum(1) / n[B].sum(1); return f'{np.exp(a.sum() / n.sum()):.2f} [{np.exp(np.quantile(r, .025)):.2f},{np.exp(np.quantile(r, .975)):.2f}]'
    for nm, S in (('11-20', slice(10, 20)), ('other', slice(20, 25))):
        for d in (0, 1, 2):
            m = (D[:, S] == d) if d < 2 else (D[:, S] >= 2); print(nm, f'{d}{"+" if d == 2 else ""} one-input operations: {m.sum()} worlds, share of bill {(old[:, S] * m).sum() / old[:, S].sum():.2f}; kinds/registered shuffle', g(np.log(X / old)[:, S], m), '; rule/registered shuffle', g(np.log(rule / old)[:, S], m), '; sums kinds', round((X[:, S] * m).sum() / (old[:, S] * m).sum(), 2), 'rule', round((rule[:, S] * m).sum() / (old[:, S] * m).sum(), 2), ('; kinds/typical shuffle ' + g(np.log(X[:, S] / avg), m)) if nm == '11-20' else '')
    SA = {(m, t.tobytes()) for m, t in tabs(formula, 30000, 9)}; F = [x for l in O for w in l[20:] for x in w]
    print('foreign operations used:', len(F), 'also made by the first family (30,000 draws):', round(np.mean([(m, t.tobytes()) in SA for m, t in F]), 3), '; ignoring one input:', round(np.mean([cls_(t) in ('projection', 'depends on one input') for _, t in F]), 3), '; first family ops in the lives ignoring one input:', round(np.mean([cls_(t) in ('projection', 'depends on one input') for l in O for w in l[:20] for _, t in w]), 3))
    print('foreign worlds with at least one shared operation', round(np.mean([any((m, t.tobytes()) in SA for m, t in w) for l in O for w in l[20:]]), 2))
