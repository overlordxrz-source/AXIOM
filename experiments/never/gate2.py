"""Gate 2 (exploratory, 23 December 2026): inside the kind 'repeated blocks', what tells the right block length: size, the machine's own run, or experience with other branches? All failed tries charged, the run too (2,000 steps). Experience: 5 folds of whole branches; its own cost is reported beside, not charged."""
import sys, time, collections, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, gate1b as G
t0 = time.time(); z = np.load('scratch/never/left7.npz'); H, br = z['m'], z['branch']; ST = G.STEPS; O, C = np.zeros((len(H), len(ST)), bool), np.zeros((len(H), len(ST)))
for j, (l, T) in enumerate(ST): r, c = G.blocks(H, l, T, 3000, 2000); O[:, j], C[:, j] = r == 1, c
k = O.any(1); O, C, H, br = O[k], C[k], H[k], br[k]; n = len(H); print('machines some block description proves:', n, 'in', len(set(br.tolist())), 'branches', f'[{time.time() - t0:.0f}s]'); L = np.array([l for l, T in ST]); TT = np.array([T for l, T in ST])
RUN = 2000
def own(tr):   # how well does the tape repeat with step l? share of equal cells, corrected for what chance would give
    t, p, q = np.zeros(2 * RUN + 3, np.int8), RUN + 1, 0; lo = hi = p
    for _ in range(RUN): x = int(tr[2 * q + t[p]]); t[p] = x & 1; p += 1 if x & 2 else -1; q = x >> 2; lo, hi = min(lo, p), max(hi, p)
    a = t[lo:hi + 1]; m = a.mean(); ch = m * m + (1 - m) ** 2; return np.array([((a[l:] == a[:-l]).mean() - ch) / (1 - ch + 1e-9) if len(a) > 2 * l else 0. for l in range(1, 17)])
A = np.array([own(h) for h in H]); bill = lambda S, extra=0: np.array([np.cumsum(C[i, o])[O[i, o].argmax()] for i, o in enumerate(np.argsort(-S, axis=1, kind='stable'))]) + extra
size = -np.arange(len(ST))[None].repeat(n, 0).astype(float); told = np.where(O, C, np.inf).min(1); arms = {'size order (no memory)': bill(size)}
for w in (0, .02, .05, .1, .2): arms[f'own run, penalty {w} per cell (no memory)'] = bill(A[:, L - 1] - w * L - .3 * (TT - 2), RUN)
ub = np.unique(br); f = dict(zip(ub.tolist(), np.random.default_rng(0).integers(0, 5, len(ub)))); f = np.array([f[b] for b in br]); E, B, SH = np.zeros_like(C), np.zeros_like(C), np.zeros_like(C); rng = np.random.default_rng(1)
def greedy(o, c):
    left, s, r = np.ones(len(o), bool), np.zeros(o.shape[1]), o.shape[1]
    while r and left.any(): g = o[left].sum(0) / c[left].mean(0); g[s > 0] = -1; j = int(g.argmax()); s[j] = r; r -= 1; left &= ~o[:, j]
    return np.where(s > 0, s, -np.arange(o.shape[1]))
def fit(X, y, c):   # success per move, logistic on own-run score, size, threshold and one constant per description
    w = np.zeros(X.shape[1])
    for _ in range(25): p = 1 / (1 + np.exp(-X @ w)); g = X.T @ (y - p) - 1. * w; Hs = (X * (p * (1 - p))[:, None]).T @ X + np.eye(len(w)); w += np.linalg.solve(Hs, g)
    return w
X = np.concatenate([np.stack([A[:, L - 1], np.maximum.accumulate(A, 1)[:, L - 1], (A.argsort(1).argsort(1))[:, L - 1] / 16.], 2), np.eye(len(ST))[None].repeat(n, 0)], 2)
for q in range(5):
    te, tr = f == q, f != q; E[te] = greedy(O[tr], C[tr]); perm = rng.permutation(tr.sum()); lc = np.log(C[tr].mean(0))
    w = fit(X[tr].reshape(-1, X.shape[2]), O[tr].ravel().astype(float), 0); B[te] = np.log(1 / (1 + np.exp(-(X[te] @ w))) + 1e-9) - lc; w = fit(X[tr][perm].reshape(-1, X.shape[2]), O[tr].ravel().astype(float), 0); SH[te] = np.log(1 / (1 + np.exp(-(X[te] @ w))) + 1e-9) - lc
arms['experience only (order learned on other branches)'] = bill(E); arms['experience and own run'] = bill(B, RUN); arms['the same, runs and outcomes re-dealt'] = bill(SH, RUN)
if len(sys.argv) > 1:   # gate 2b, second try after gate 2: a simple mix, every setting chosen on the training folds
    ws, ts, ls = (0, .02, .035, .05, .07, .1), (.1, .3, .6), (0, .05, .1, .2, .4, .8); lf = lambda tr: np.log((O[tr].sum(0) + .5) / C[tr].mean(0)); keep = dict(list(arms.items())[:1] + [('experience only (order learned on other branches)', arms['experience only (order learned on other branches)'])]); M = {x: np.zeros_like(C) for x in ('own', 'mix', 'mixshuf')}; pick = {}
    mk = lambda w, t, l, e: A[:, L - 1] - w * L - t * (TT - 2) + l * (e - e.mean()) / e.std()
    for q in range(5):
        te, tr = f == q, f != q; best_ = {}
        for x in M:
            for w in ws:
                for t in ts:
                    for l in (ls if x != 'own' else (0,)):
                        g = np.zeros(len(H))   # experience for a training machine comes from the other training folds only
                        for q2 in [v for v in range(5) if v != q]: t2 = (f == q2); e = lf(tr & ~t2); e = e if x != 'mixshuf' else e[np.random.default_rng([5, q, q2]).permutation(len(e))]; g[t2] = bill(mk(w, t, l, e))[t2] if False else np.array([np.cumsum(C[i, o])[O[i, o].argmax()] for i in np.where(t2)[0] for o in [np.argsort(-mk(w, t, l, e)[i], kind='stable')]])
                        m = g[tr].mean()
                        if x not in best_ or m < best_[x][0]: best_[x] = (m, w, t, l)
            _, w, t, l = best_[x]; e = lf(tr); e = e if x != 'mixshuf' else e[np.random.default_rng([6, q]).permutation(len(e))]; M[x][te] = mk(w, t, l, e)[te]; pick.setdefault(x, []).append((w, t, l))
    arms = {**keep, 'own run, settings from training (no memory)': bill(M['own'], RUN), 'own run and experience, simple mix': bill(M['mix'], RUN), 'the same, experience dealt to the wrong descriptions': bill(M['mixshuf'], RUN)}; print('   settings picked (per cell, per threshold, weight of experience):', pick)
uu, kk = np.unique(br, return_inverse=True); W = np.stack([np.bincount(rng.integers(0, len(uu), len(uu)), minlength=len(uu)) for _ in range(4000)]).astype(float); best = min((a for a in arms if 'no memory' in a), key=lambda a: arms[a].mean()); b = arms[best]
for a, x in arms.items(): r = (W @ np.bincount(kk, x)) / (W @ np.bincount(kk, b)); print(f'   {a:52s} mean {x.mean():8.0f} median {np.median(x):7.0f} | mean over best without memory {x.mean() / b.mean():.2f} [{np.percentile(r, 2.5):.2f}, {np.percentile(r, 97.5):.2f}]')
print(f'   told the right one: mean {told.mean():.0f}, median {np.median(told):.0f} | best without memory: {best} | cost of trying everything on everything (the experience): {C.sum():.0f}'); print(f'[{time.time() - t0:.0f}s]')
