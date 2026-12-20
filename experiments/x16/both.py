"""EXPLORATORY (after gate 0 was scored; asked for by its fixed rule on orientation). Saved networks, spent families. Can the turn between two surfaces be found WITHOUT labels by looking at both pools?
 net        the network's own descriptions, as before
 read       descriptions read out as the three attributes (one read-out, fitted once on trained kinds and the practised population), matched as they are
 pair128 / pair1024   the same, after the one of the 48 turns under which the two pools' distributions agree best (128 or 1,024 unlabelled readings each)
 label32    the turn chosen with 32 known pairs (other items): what a perfect choice would give
 gw         Gromov-Wasserstein as before;  gw+net: started only from the network's match;  gw+pair: started only from pair128's match;  gw+label32
python both.py SEED > json in results/X16/both_SEED.json"""
import sys; sys.path.insert(0, 'experiments/x16'); seed = int(sys.argv[1]); from g0 import *
net = networks(seed, ('true',))['true']; r = G(seed, 20); K = list(KINDS); Ds, Xs = [], []
for t in range(96): F = Face(KINDS[K[t % 16]], r); u, x = WORLD['asym'](r, 128), WORLD['asym'](r, 32); s = F.stat(u); Ds.append(phi(net, F.z(x, s), F.z(u[:64], s))); Xs.append(x)
Ds, Xs = np.concatenate(Ds), np.concatenate(Xs); mu, sc = Ds.mean(0), Ds.std(0).mean(); rd = lambda d: krr((Ds - mu) / sc, Xs, (d - mu) / sc, 1e-2)
TU = lambda h, X: act(h, X)
def agree(A, B):
    """for each turn h: gap between the sorted marginals of the turned pool A and of pool B, plus the 3-d energy distance as a tie-breaker of equal weight"""
    sb = np.sort(B, 0); q = []; Bs = B[:256]; bb = np.sqrt(E.Memory.dist(Bs, Bs)).mean()
    for h in H: t = TU(h, A); ts = t[:256]; q.append(np.abs(np.sort(t, 0) - sb).mean() + 2 * np.sqrt(E.Memory.dist(ts, Bs)).mean() - np.sqrt(E.Memory.dist(ts, ts)).mean() - bb)
    return int(np.argmin(q))
def polish(DJ, X, T, n):
    """align.gw from ONE start"""
    A = DJ / DJ.mean(); d = np.sqrt(E.Memory.dist(X, X)); B = d / d.mean(); a2, b2 = (A ** 2).mean(1), (B ** 2).mean(1)
    for eps in (.05, .02, .01):
        for _ in range(12): T = AL.sink(a2[:, None] + b2[None] - 2 * A @ T @ B.T, eps, 30)
    return T @ X * n
rec = []; FA = fam('x14')
for i, (a, b) in enumerate(pairs(FA, 66, G(seed, 21))):
    for p, w in enumerate(('asym', f'new{(i + seed) % 6}')):
        r = G(seed, 22, i, p); I, J = Face(FA[a], r), Face(FA[b], r); W = WORLD[w]; u, v, x, l = W(r, 1024), W(r, 1024), W(r, 64), W(r, 32); sI, sJ = I.stat(u[:128]), J.stat(v[:128]); cI, cJ = I.z(u[:64], sI), J.z(v[:64], sJ)
        A, B = [phi(net, F.z(np.concatenate([x, l, k]), s), c) for F, k, s, c in ((I, u, sI, cI), (J, v, sJ, cJ))]; a_, b_ = rd(A), rd(B); xa, la, ua = a_[:64], a_[64:96], a_[96:]; xb, lb, ub = b_[:64], b_[64:96], b_[96:]
        t128, t1k = agree(ua[:128], ub[:128]), agree(ua, ub); tl = int(np.argmin([((TU(h, la) - lb) ** 2).sum(1).mean() for h in H])); o = dict(net=ranks(A[:64], B[:64]).mean(), read=ranks(xa, xb).mean(), pair128=ranks(TU(H[t128], xa), xb).mean(), pair1024=ranks(TU(H[t1k], xa), xb).mean(), label32=ranks(TU(H[tl], xa), xb).mean())
        UI, UJ = I.z(u[:128], sI), J.z(v[:128], sJ); ZI, ZJ = I.z(x, sI), J.z(x, sJ); (kI, _), (kJ, DJ) = comps(UI), comps(UJ); X0 = kI['isomap'][0]; fr = Frame(X0); g, _ = gwc(DJ, X0, r, [fr.canon(kJ[n][0], [kJ[n][0]])[0] for n in ('isomap', 'pca')]); IA = kI['isomap'][1](ZI); sco = lambda g: ranks(IA, krr(UJ, g, ZJ)).mean(); o['gw'] = sco(g)
        for n, t in (('gw+net', HID), ('gw+pair', t128), ('gw+label32', tl)): o[n] = sco(polish(DJ, X0, AL.sink(E.Memory.dist(ub[:128], TU(H[t], ua[:128])) / .02, .5), 128))
        rec.append(dict(a=a, b=b, pop=w, p=p, t=[t128, t1k, tl], **{k: round(float(z), 3) for k, z in o.items()}))
json.dump(rec, open(f'{OUT}/both_{seed}.json', 'x'))
