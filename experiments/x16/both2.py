"""EXPLORATORY, second version of both.py: the 48 turns act inside the network's description space (each fitted once on trained kinds and the practised population: description of x -> description of the turned x), so that 'no turn' is exactly the network as it is.
 net | pair (turn chosen without labels: the one that brings the two pools' clouds closest, energy distance; 128 or 512 readings) | pair+ (the same, but a turn is used only if it beats 'no turn' by a margin set on trained kinds, where at most 5% may be turned) | label32 (turn chosen with 32 known pairs).   python both2.py SEED"""
import sys; sys.path.insert(0, 'experiments/x16'); seed = int(sys.argv[1]); from g0 import *
net = networks(seed, ('true',))['true']; r = G(seed, 30); K = list(KINDS); Ds, Ts = [], []
for t in range(96): F = Face(KINDS[K[t % 16]], r); u, x = WORLD['asym'](r, 128), WORLD['asym'](r, 24); s = F.stat(u); d = phi(net, F.z(np.concatenate([x] + [q(x) for q in Tw['asym']]), s), F.z(u[:64], s)); Ds.append(d[:24]); Ts.append(d[24:].reshape(48, 24, -1).transpose(1, 0, 2))
Ds, Ts = np.concatenate(Ds), np.concatenate(Ts); mu, sc = Ds.mean(0), Ds.std(0).mean(); hold = len(Ds) * 3 // 4; best = min((1e-4, 1e-3, 1e-2, 1e-1, 1.), key=lambda l: ((krr((Ds[:hold] - mu) / sc, Ts[:hold].reshape(hold, -1), (Ds[hold:] - mu) / sc, l) - Ts[hold:].reshape(len(Ds) - hold, -1)) ** 2).mean())
def turns(d): o = krr((Ds - mu) / sc, Ts.reshape(len(Ds), -1), (d - mu) / sc, best).reshape(len(d), 48, -1); o[:, HID] = d; return o
mdist = lambda a, b: np.sqrt(E.Memory.dist(a, b)).mean()
def gaps(TA, B): return np.array([2 * mdist(TA[:, h], B) - mdist(TA[:, h], TA[:, h]) for h in range(48)])
def one(M, a, b, w, r):
    I, J = Face(M[a], r), Face(M[b], r); W = WORLD[w]; u, v, x, l = W(r, 1024), W(r, 1024), W(r, 64), W(r, 32); A, B = [phi(net, F.z(np.concatenate([x, l, k]), F.stat(k[:128])), F.z(k[:64], F.stat(k[:128]))) for F, k in ((I, u), (J, v))]
    T = turns(A[:608]); lv = np.array([ranks(T[:64, h], B[:64]).mean() for h in range(48)]); g1, g2 = gaps(T[96:224], B[96:224]), gaps(T[96:], B[96:608]); tl = int(np.argmin([((T[64:96, h] - B[64:96]) ** 2).sum(1).mean() for h in range(48)])); return lv, g1, g2, tl
cal = []; r = G(seed, 31)
for i, (a, b) in enumerate(pairs(KINDS, 40, r)): _, g1, g2, _ = one(KINDS, a, b, 'asym', G(seed, 32, i)); cal.append((g1[HID] - g1.min(), g2[HID] - g2.min()))
th = np.quantile(np.array(cal), .95, 0); rec = []; FA = fam('x14')
for i, (a, b) in enumerate(pairs(FA, 66, G(seed, 33))):
    for p, w in enumerate(('asym', f'new{(i + seed) % 6}')):
        lv, g1, g2, tl = one(FA, a, b, w, G(seed, 34, i, p)); c1, c2 = int(g1.argmin()), int(g2.argmin()); d1, d2 = (c1 if g1[HID] - g1.min() > th[0] else HID), (c2 if g2[HID] - g2.min() > th[1] else HID)
        rec.append(dict(a=a, b=b, pop=w, p=p, t=[c1, c2, d1, d2, tl], **{n: round(float(lv[h]), 3) for n, h in (('net', HID), ('pair128', c1), ('pair512', c2), ('pair128+', d1), ('pair512+', d2), ('label32', tl))}))
json.dump(dict(lam=best, th=th.tolist(), rec=rec), open(f'{OUT}/both2_{seed}.json', 'x'))
