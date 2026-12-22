"""My own check of REVIEW_I2_I3 findings 1-3, written without the reviewer's code; fresh pairs and rotations. python i3_own_check.py SEED | sum
Expected before running: a known imposed turn is found in under 12% of pairs with 4 labels and under 20% with 32; random rotations gain within 1 point of the 48 turns; plain regression with 32 labels reaches at least 85."""
import sys, os, json, numpy as np
if sys.argv[1] == 'sum':
    W = [json.load(open(f'results/IDEAS/own_check_{s}.json')) for s in range(6)]; t = 2.571 / 6 ** .5; L = ['Own check of REVIEW_I2_I3 findings 1-3: 6 seeds x 24 fresh pairs, X14 true networks, unfamiliar families. +- 95% t over seeds']
    f = lambda p, k, b=None: (lambda d: f'{d.mean():+.1f} +- {t * d.std(ddof=1):.1f}')(np.array([np.mean([e[k] - (e[b] if b else 0) for e in w if e['p'] == p]) for w in W]))
    L.append(f'known turn imposed on practised pairs: untouched {f("ctl", "clean")} | turned {f("ctl", "net")} | right fitted map {f("ctl", "right")} | 4 labels {f("ctl", "t4")} | 32 labels {f("ctl", "t32")}')
    L.append('  finds the right turn (chance 2%): ' + ' | '.join(f'{k} labels {100 * np.mean([e[f"hit{k}"] for w in W for e in w if e["p"] == "ctl"]):.0f}%' for k in (4, 32)) + f'; 32 labels minus right map {f("ctl", "t32", "right")}')
    for p in ('asym', 'new'): L.append(f'{"practised" if p == "asym" else "changed"}: net {f(p, "net")} | turns 4 / 32 labels {f(p, "t4", "net")} / {f(p, "t32", "net")} | random rotations 4 / 32 {f(p, "r4", "net")} / {f(p, "r32", "net")} | regression on raw readings, 32 labels {f(p, "raw32")} ({f(p, "raw32", "net")})')
    open('results/IDEAS/own_check.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L)); sys.exit()
src = open('experiments/ideas/i3_check.py').read().split('RHO, BETA, LAMS')[0]; exec(src)
from scipy.special import ndtri, ndtr
S = json.load(open(f'results/IDEAS/i3_{seed}.json')); rho, be, lam = S['rho'], S['beta'], S['lam']; g_ = lambda n: (np.arange(n) + .5) / n
rq = np.random.default_rng([4242, seed]); Rm = []
for h in range(48): q, d = np.linalg.qr(rq.normal(size=(3, 3))); Rm.append(q * np.sign(np.diag(d)))
Rm[HID] = np.eye(3); Q = QX['asym']; gq = g_(len(Q))
def spin(x): z = ndtri(np.clip(np.stack([np.interp(x[:, j], Q[:, j], gq) for j in range(3)], 1), 1e-6, 1 - 1e-6)); return [np.stack([np.interp(ndtr(z @ R.T)[:, j], gq, Q[:, j]) for j in range(3)], 1) for R in Rm]
X, Y = [], []
for t in range(96):
    F = Face(KINDS[K[t % 16]], rq); u, x = WORLD['asym'](rq, 128), WORLD['asym'](rq, 24); s = F.stat(u); d = phi(net, F.z(np.concatenate([x] + spin(x)), s), F.z(u[:64], s)); X.append(d[:24]); Y.append(d[24:].reshape(48, 24, -1).transpose(1, 0, 2).reshape(24, -1))
X, Y = np.concatenate(X), np.concatenate(Y); m2, s2 = X.mean(0), X.std(0).mean()
def rots(d): o = krr((X - m2) / s2, Y, (d - m2) / s2, LAM).reshape(len(d), 48, -1); o[:, HID] = d; return o
P0 = np.random.default_rng(5).random((6, 3)); inv = lambda g: int(np.argmin([np.abs(Tw['asym'][k](Tw['asym'][g](P0)) - P0).sum() for k in range(48)]))
def fam48(T, B):
    D = np.stack([E.Memory.dist(T[:64, h], B[:64]) for h in range(48)]); Lh = np.stack([E.Memory.dist(T[64:96, h], B[64:96]) for h in range(48)]); gap = np.array([2 * md(T[96:, h], B[96:]) - md(T[96:, h], T[96:, h]) for h in range(48)])
    Lh = Lh / np.median(Lh[HID]); lw = prior(rho) - be * (gap - gap.min()) / (np.median(np.abs(gap - np.median(gap))) + 1e-9); lev = np.array([rk(D[h]).mean() for h in range(48)]); o = {}
    for k in (4, 32): o[k] = int(np.argmax(lw + sum(like(Lh, i, lam) for i in rq.permutation(32)[:k])))
    return lev, o
def pair(a, b, w, g=None):
    I, J = Face(FA[a], rq), Face(FA[b], rq); W = WORLD[w]; u, v, x, l = W(rq, 128), W(rq, 128), W(rq, 64), W(rq, 32); t = (lambda z: z) if g is None else Tw['asym'][g]; sI, sJ = I.stat(t(u)), J.stat(v)
    A = phi(net, I.z(np.concatenate([t(x), t(l), t(u)]), sI), I.z(t(u)[:64], sI)); B = phi(net, J.z(np.concatenate([x, l, v]), sJ), J.z(v[:64], sJ)); s0 = I.stat(u)
    return A, B, I.z(np.concatenate([t(x), t(l)]), sI), J.z(np.concatenate([x, l]), sJ), float(ranks(phi(net, I.z(x, s0), I.z(u[:64], s0)), B[:64]).mean())
FA = fam('x14'); rec = []
for i, (a, b) in enumerate(pairs(FA, 24, rq)):
    for p, w in (('asym', 'asym'), ('new', f'new{(i + seed) % 6}')):
        A, B, ZI, ZJ, _ = pair(a, b, w); lt, ht = fam48(turns(A), B); lr, hr = fam48(rots(A), B); tr, te = np.arange(64, 96), np.arange(64)
        l = min((1e-3, 1e-2, 1e-1, 1.), key=lambda l: sum(((krr(ZI[np.delete(tr, k)], ZJ[np.delete(tr, k)], ZI[tr[k:k + 1]], l) - ZJ[tr[k]]) ** 2).sum() for k in range(32)))
        rec.append(dict(p=p, net=lt[HID], t4=lt[ht[4]], t32=lt[ht[32]], r4=lr[hr[4]], r32=lr[hr[32]], raw32=float(ranks(krr(ZI[tr], ZJ[tr], ZI[te], l), ZJ[te]).mean())))
    g = int(rq.choice([h for h in range(48) if h != HID])); A, B, _, _, clean = pair(a, b, 'asym', g); lv, h = fam48(turns(A), B); rec.append(dict(p='ctl', clean=clean, net=lv[HID], right=lv[inv(g)], t4=lv[h[4]], t32=lv[h[32]], hit4=float(h[4] == inv(g)), hit32=float(h[32] == inv(g))))
json.dump([{k: (v if isinstance(v, str) else float(v)) for k, v in e.items()} for e in rec], open(f'results/IDEAS/own_check_{seed}.json', 'x'))
