"""One X12 test task = one new surface. Returns accuracy on known rules, matching score, and R2, for every arm and number of correspondence examples."""
import sys, numpy as np; sys.path.insert(0, 'experiments/x12'); from align import *
KS = (0, 1, 2, 4, 8, 16, 32); NQ, NM = 300, 64
def score(xh, x, R, ids, V=None):
    """accuracy on NQ questions for every rule (a tie counts half); mean percentile of the true partner when NM items are matched by distance (50 = chance, 100 = perfect); R2;
    with V (share of the 48 symmetries under which the first item wins): the accuracy the SAME answers would have on average if each symmetry in turn were the truth. In the symmetric population accuracy minus this has mean exactly 0 for any method without a leak"""
    a, b = (E.kmany(ids, np.clip(xh[i:i + NQ], .02, .98)) for i in (0, NQ)); acc = 100 * np.where(a == b, .5, (a < b) == R).mean(); cen = 0. if V is None else 100 * np.where(a == b, .5, np.where(a < b, V, 1 - V)).mean(); D = E.Memory.dist(xh[:NM], x[:NM]); t = np.diag(D); m = 100 * (1 - ((D < t[:, None]).sum(1) + .5 * ((D == t[:, None]).sum(1) - 1)) / (NM - 1)).mean()
    return acc, m, float(1 - ((xh - x) ** 2).sum(0).mean() / ((x - x.mean(0)) ** 2).sum(0).mean()), cen
def task(maker, world, rng, pop, ids, readers, bank, plain_base=True, few=True):
    """readers: name -> Reader. ids: grammar rules used for questions."""
    I = Surf(maker, world, rng); x, kx = I.w(rng, 2 * NQ), I.w(rng, max(KS)); Z, Kz, U = I(x), I(kx), I.U; R = E.kmany(ids, x[:NQ]) < E.kmany(ids, x[NQ:]); out = {}; t = act(I.h, x); V = np.stack([E.kmany(ids, act(h, t[:NQ])) < E.kmany(ids, act(h, t[NQ:])) for h in H]).mean(0); put = lambda n, k, xh: out.__setitem__((n, k), score(xh, x, R, ids, V))
    fz, fk = feature(Z, U), feature(Kz, U); cv = conventional(U, [Z, Kz], pop, rng); u, (a, b) = bank.translate(U, [Z, Kz]); cv['memory'] = (u, [a, b]); u, (a, b) = pop.canon(u, [u, a, b])[0], pop.canon(u, [a, b]); cv['memory_c'] = (u, [a, b])
    def family(name, B, fz, fk):
        for k in KS[1:] if few else (): put(name, k, shot({n: v[1][0] for n, v in B.items()}, fz, kx[:k], {m: f[:k] for m, f in fk.items()}, {n: v[1][1][:k] for n, v in B.items()}))
    for n, v in cv.items(): put(n, 0, v[1][0])
    family('conventional', cv, fz, fk)
    if plain_base: family('ridge_only', {'mean': (None, [0 * x + pop.x.mean(0), 0 * kx + pop.x.mean(0)])}, fz, fk)
    for n, rd in readers.items():
        u, (a, b) = rd(U, [Z, Kz]); c = pop.canon(u, [a, b]); B = {n: (u, [a, b]), n + '_c': (u, c)}; put(n, 0, a); put(n + '_c', 0, c[0]); p, q, pu = rd.phi(Z, U), rd.phi(Kz, U), rd.phi(U, U); family(n, B, dict(fz, phi=E.blocks((p, pu))), dict(fk, phi=E.blocks((q, pu))))
    tk = act(I.h, kx); tu = act(I.h, I.xU); c = pop.canon(tu, [t, tk]); put('oracle_up_to_h', 0, c[0]); family('oracle_up_to_h', {'o': (tu, [t, tk]), 'oc': (tu, c)}, fz, fk)
    out['ceiling_if_h_unknown', 0] = (100 * np.maximum(V, 1 - V).mean(), 0., 0., 0.)        # exact limit for THIS surface, these rules and these questions when the 48 symmetries stay equally likely
    e = cv['ica'][1][0]; best = min(H, key=lambda h: ((act(h, e) - x) ** 2).mean()); g = best if rng.random() < .2 else H[rng.integers(48)]; put('leak_control', 0, act(g, e)); return out        # a deliberate leak of realistic quality: ICA's estimate, turned the right way on one surface in five and at random on the others. The leak check must notice it
