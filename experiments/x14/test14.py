"""Test side of X14. Two surfaces I, J; independent unlabelled pools of 128 readings each; nobody is told the attributes, the population or a reference surface.
match    : percentile of the true partner of an item on I among NM items on J, each reading described on its own (50 = chance)
transfer : C answered comparisons on I under a rule nobody names, then NQ questions about J; one fixed learner for every system. acc: ten rules no network was trained on; old: ten practised ones
twin     : match against a scrambled twin of J (same unlabelled distribution, partners shuffled in cells). Any honest method averages 50"""
import sys; sys.path.insert(0, 'experiments/x14'); from x14 import *
import align as AL; from align import Pop, ica, krr, gw, Bank
from sklearn.manifold import Isomap
from scipy.optimize import linear_sum_assignment
NM, C, NQ = 64, 64, 200; LAMS = np.array([1e-3, 1e-2, 1e-1, 1., 10., 100.])
class Frame(Pop):
    """X12's aligner, with surface I's own pool estimates in place of the known population"""
    def __init__(s, u): s.x = u; s.q = np.quantile(u, AL.QG, 0)
def comps(U):
    """component estimates of one surface from its own pool: name -> (pool estimates, function for new readings)"""
    V = np.linalg.svd(U - U.mean(0), full_matrices=False)[2][:3].T; m = U.mean(0); p = (U - m) @ V; o = dict(pca=(p, lambda z: (z - m) @ V))
    a, _ = ica(p, []); f = AL.FastICA(3, whiten='unit-variance', max_iter=400, tol=1e-3, random_state=0).fit(p); o['ica'] = (f.transform(p), lambda z: f.transform((z - m) @ V))
    try: iso = Isomap(n_neighbors=10, n_components=3).fit(U); e = iso.embedding_; o['isomap'] = (e, iso.transform); g = AL.FastICA(3, whiten='unit-variance', max_iter=400, tol=1e-3, random_state=0).fit(e); o['isomap_ica'] = (g.transform(e), lambda z: g.transform(iso.transform(z))); D = iso.dist_matrix_
    except Exception: o['isomap'], o['isomap_ica'] = o['pca'], o['ica']; D = np.sqrt(E.Memory.dist(U, U))
    return o, D
def conventional(I, J, ZI, ZJ, rng):
    """name -> descriptions of the readings ZI (on I) and ZJ (on J) in I's frame"""
    a, DI = comps(I.U); b, DJ = comps(J.U); o = {}
    for n in a: u, f = a[n]; v, g = b[n]; o[n] = (f(ZI), Frame(u).canon(v, [g(ZJ)])[0])
    u, f = a['isomap']; g = gw(DJ, u, rng, [Frame(u).canon(b[n][0], [b[n][0]])[0] for n in ('isomap', 'pca')]); o['gw'] = (f(ZI), krr(J.U, g, ZJ)); return o
def unit(a, b): m = np.concatenate([a, b]); c, s = m.mean(0), m.std(0).mean() + 1e-9; return (a - c) / s, (b - c) / s
def pct(A, B): D = E.Memory.dist(A, B); t = np.diag(D)[:, None]; return float(100 * (1 - ((D < t).sum(1) + .5 * ((D == t).sum(1) - 1)) / (len(D) - 1)).mean())
def exact(A, B): D = E.Memory.dist(A, B); i, j = linear_sum_assignment(D); return 100 * float((D.argmin(1) == np.arange(len(D))).mean()), 100 * float((i == j).mean())          # nearest is the partner; partner under the best one-to-one assignment of the whole list (secondary, uses the complete set)
def lift(z): d = z.shape[1]; r = np.random.default_rng([d, 1406]); O, p = r.normal(size=(d, 300)) / d ** .5, r.uniform(0, 6.283, 300); s = z * (3 / d) ** .5; return np.c_[s, np.cos(z @ O * .7 + p) * (2 / 300) ** .5 * 1.7]
def learn(Fa, Y, Fb):
    """ridge on answered comparisons, one column per rule; penalty by exact leave-one-out per rule; no intercept (swapping the two items flips the answer)"""
    K = Fa @ Fa.T; w, V = np.linalg.eigh(K); w = np.maximum(w, 0); out = np.zeros((len(Fb), Y.shape[1])); best = np.full(Y.shape[1], 9e9); VY, KB = V.T @ Y, Fb @ Fa.T @ V
    for l in LAMS * w.mean():
        g = 1 / (w + l); al = V @ (g[:, None] * VY); r = al / ((V ** 2) @ g)[:, None]; e = (r ** 2).mean(0); b = e < best; best[b] = e[b]; out[:, b] = (KB @ (g[:, None] * VY))[:, b]
    return out
def shuffle(rng, world, cells=4):
    """the twin's map: shuffles cells of the population's quantile cube and shifts inside them (wrapping), so the population is kept exactly and partners are lost"""
    Q = QX[world]; n = cells ** 3; pi, sh = rng.permutation(n), rng.random((n, 3)); ap = lambda f, v: np.stack([f(v[:, j], j) for j in range(3)], 1)
    def f(x): u = np.clip(ap(lambda v, j: np.interp(v, Q[:, j], _gq), x), 0, 1 - 1e-9) * cells; c = u.astype(int); i = c @ [cells ** 2, cells, 1]; k = pi[i]; r = (u - c + sh[i]) % 1; v = (np.stack([k // cells ** 2, k // cells % cells, k % cells], 1) + r) / cells; return ap(lambda t, j: np.interp(t, _gq, Q[:, j]), v)
    return f
_gq = (np.arange(200000) + .5) / 200000
def task(I, J, world, rng, ids, nets, bank=None, tJ=None):
    """one pair of surfaces. tJ: the relation taken as true on J (part B). Returns system -> dict(match, twin, acc, cen)"""
    W = WORLD[world]; x, xa, xb = W(rng, NM), W(rng, 2 * C), W(rng, 2 * NQ); sh = shuffle(rng, world); s = tJ or (lambda v: v); ZI = I(np.concatenate([x, xa])); ZJ = J(np.concatenate([s(x), s(sh(x)), s(xb)]))
    d = conventional(I, J, ZI, ZJ, rng)
    if bank is not None: ui, (a,) = bank.translate(I.U, [ZI]); uj, (b,) = bank.translate(J.U, [ZJ]); d['memory'] = (a, b); d['memory_c'] = (a, Frame(ui).canon(uj, [b])[0])
    for n, net in nets.items():
        with torch.no_grad(): ph = lambda r, U: net(torch.tensor(np.asarray(r, np.float32))[None], torch.tensor(U[:NS])[None])[0].numpy().astype(float)
        with torch.no_grad(): pi, pj, ui, uj = ph(ZI, I.U), ph(ZJ, J.U), ph(I.U, I.U), ph(J.U, J.U)
        d[n] = (pi, pj); a, b = [(lambda V, m, f: (f.transform((u - m) @ V), f.transform((p - m) @ V)))(V := np.linalg.svd(u - u.mean(0), full_matrices=False)[2][:3].T, m := u.mean(0), AL.FastICA(3, whiten='unit-variance', max_iter=400, tol=1e-3, random_state=0).fit((u - m) @ V)) for u, p in ((ui, pi), (uj, pj))]
        d[n + '_c'] = (a[1], Frame(a[0]).canon(b[0], [b[1]])[0])
    R = lambda v, k: np.where(E.kmany(ids, v[:k]) < E.kmany(ids, v[k:]), 1., -1.); Ya, Yb = R(xa, C), R(xb, NQ); V = np.mean([R(act(h, act(J.h, xb)), NQ) > 0 for h in H], 0) if world == 'sym' else None; out = {}
    for n, (a, b) in d.items():
        a, b = unit(a, b); fa, fb = lift(a[NM:]), lift(b[2 * NM:]); p = learn(fa[:C] - fa[C:], Ya, fb[:NQ] - fb[NQ:]) > 0
        t1, asg = exact(a[:NM], b[:NM]); out[n] = dict(match=pct(a[:NM], b[:NM]), top1=t1, assign=asg, twin=pct(a[:NM], b[NM:2 * NM]), acc=100 * float((p == (Yb > 0))[:, :10].mean()), old=100 * float((p == (Yb > 0))[:, 10:].mean()), **({} if V is None else dict(cen=100 * float(np.where(p, V, 1 - V)[:, :10].mean()))))
    fa, fb = lift(xa * 4 - 2), lift(xb * 4 - 2); p = learn(fa[:C] - fa[C:], Ya, fb[:NQ] - fb[NQ:]) > 0; out['oracle'] = dict(match=100., twin=50., acc=100 * float((p == (Yb > 0))[:, :10].mean()), old=100 * float((p == (Yb > 0))[:, 10:].mean()))
    a, b = unit(*d['gw']); tb = b[NM:2 * NM].copy(); k = rng.random(NM) < .1; tb[k] = a[:NM][k]; p = rng.random((NQ, Yb.shape[1])) < .5; k = rng.random(NQ) < .1; p[k] = (Yb > 0)[k]          # deliberate leaks: one twin partner in ten, one answer in ten
    out['leak'] = dict(match=50., twin=pct(a[:NM], tb), acc=100 * float((p == (Yb > 0))[:, :10].mean()), **({} if V is None else dict(cen=100 * float(np.where(p, V, 1 - V)[:, :10].mean())))); return out
