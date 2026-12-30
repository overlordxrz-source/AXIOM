"""MISSING1. Does a trait that the home kind lacks and the other kind has foretell that one check of the other kind beats ten of the home kind?
Flag for an ordered pair of kinds (home, other): some listed trait was never seen in the home kind and in at least 20% of the other kind. Read from one half of the objects, without running any function.
Refutations are counted on the other half. Exact chances over all objects, only the five starting objects are drawn.
Rival: as many pairs of kinds, those that differ most in general (how often each character or byte occurs)."""
import numpy as np
from math import comb
START, MANY, PER_HOME, BOOT, PERM, CAP, SEEN = 5, (1, 2, 5, 10, 20), 14, 200, 2000, 3000, .2


def flags(T, kind):                                        # T: traits x objects (reference half)
    ks = np.unique(kind); f = np.array([[T[t, kind == k].mean() for k in ks] for t in range(len(T))]); return ((f[:, :, None] == 0) & (f[:, None, :] >= SEEN)).any(0), f
def table(O, kind, parts, n_parts, seed):
    """refuted share for every home: by m more home objects, and by one object of every other kind; for the functions as they are and drawn again BOOT times"""
    r = np.random.default_rng(seed); ks = np.unique(kind); at = [np.flatnonzero(kind == k) for k in ks]; w = np.vstack([np.ones(n_parts), r.multinomial(n_parts, np.ones(n_parts) / n_parts, BOOT)]).astype(np.float32); W = np.ones((BOOT + 1, len(O)), np.float32)
    for c in range(parts.shape[1]): q = parts[:, c]; W *= np.where(q >= 0, w[:, q], 1)
    K = len(ks); H, X, Z, distinct = np.zeros((BOOT + 1, K, len(MANY))), np.zeros((BOOT + 1, K, K)), np.zeros((BOOT + 1, K, 1)), [set() for _ in ks]
    for h in range(K):
        for _ in range(PER_HOME):
            c = r.permutation(at[h]); g = np.unique(O[:, c[:START]], axis=0, return_inverse=True)[1].ravel(); order = np.argsort(g, kind='stable'); I, J = [], []
            for m in np.split(order, np.flatnonzero(np.diff(g[order])) + 1):
                if len(m) > 1: a, b = np.triu_indices(len(m), 1); I.append(m[a]); J.append(m[b])
            if not I: continue
            I, J = np.concatenate(I), np.concatenate(J)
            if len(I) > CAP: q = r.choice(len(I), CAP, replace=False); I, J = I[q], J[q]
            distinct[h] |= set(zip(I.tolist(), J.tolist())); D = O[I] != O[J]; rest = c[START:]; n = len(rest); miss = D[:, rest].sum(1); v = W[:, I] * W[:, J]
            G = np.array([[1 - comb(n - k, m) / comb(n, m) for m in MANY] for k in range(n + 1)], np.float32)[miss]; E = np.stack([D[:, at[o]].mean(1) for o in range(K)], 1).astype(np.float32); s = v.sum(1, keepdims=True); s = np.maximum(s, 1e-9)
            H[:, h] += v @ G / s; X[:, h] += v @ E / s; Z[:, h] += (v.sum(1, keepdims=True) > 0)
    return H / np.maximum(Z, 1), X / np.maximum(Z, 1), np.array([len(d) for d in distinct])
def worth(home, other): e = np.interp(other, np.r_[0, home], np.r_[0, np.log2(MANY) + 1]); return e if e < 1 else 2 ** (e - 1)


def judge(O, kind, parts, n_parts, T, ref_kind, S, seed=1):
    """S: kinds x symbols, share of each symbol in the reference half (for the rival)"""
    r = np.random.default_rng(seed); F, freq = flags(T, ref_kind); H, X, distinct = table(O, kind, parts, n_parts, seed); K = len(F); off = ~np.eye(K, dtype=bool); ok = distinct >= 30; use = off & ok[:, None]; F = F & use; U = use & ~F; ten = MANY.index(10)
    gain = X - H[:, :, ten][:, :, None]; nf = int(F.sum()); out = dict(kinds=K, flagged=nf, homes=int(F.any(1).sum()), unflagged=int(U.sum()), distinct=distinct.tolist())
    if nf < 8 or out['homes'] < 3 or U.sum() < 8: return dict(out, verdict='TOO FEW')
    dist = np.abs(S[:, None] - S[None]).sum(2); dist[~use] = -1; R = np.zeros_like(F); R.ravel()[np.argsort(-dist.ravel(), kind='stable')[:nf]] = True
    mean = lambda A, M, w: (A * M * w).sum() / max((M * w).sum(), 1e-9); vals = {k: [] for k in ('F', 'U', 'F-U', 'F-R')}
    for b in range(BOOT + 1):
        c = np.ones(K) if b == 0 else r.multinomial(K, np.ones(K) / K); w = np.outer(c, c); f, u, z = (mean(gain[b], M, w) for M in (F, U, R))
        if (F * w).sum() == 0 or (U * w).sum() == 0 or (R * w).sum() == 0: continue
        for k, v in zip(vals, (f, u, f - u, f - z)): vals[k].append(v)
    q = {k: (v[0], *np.quantile(v[1:], [.025, .975])) for k, v in vals.items()}
    perm = []                                              # the kinds' trait profiles dealt out again: same flags, wrong kinds
    F0 = flags(T, ref_kind)[0]
    for _ in range(PERM): p = r.permutation(K); G = F0[p][:, p] & use; perm.append(gain[0][G].mean() - gain[0][use & ~G].mean() if G.any() and (use & ~G).any() else 0)
    p = (1 + np.sum(np.array(perm) >= q['F-U'][0])) / (PERM + 1); hs = lambda M: np.array([mean(np.repeat(H[0, :, m][:, None], K, 1), M, 1) for m in range(len(MANY))])
    v = 'HELD' if q['F'][1] > 0 and p < .05 else 'FAILED' if q['F'][2] < 0 or (p >= .05 and q['F-U'][2] < .1) else 'OPEN'
    return dict(out, verdict=v, draws=[np.array(v) for v in (vals['F'], vals['U'], vals['F-U'], vals['F-R'])], perm=np.array(perm), q=q, p=p, worthF=worth(hs(F), mean(X[0], F, 1)), worthU=worth(hs(U), mean(X[0], U, 1)), worthR=worth(hs(R), mean(X[0], R, 1)), overlap=float((F & R).sum() / nf), right=float((gain[0][F] > 0).mean()), wrong=float((gain[0][U] > 0).mean()), F=F, gain=gain[0], freq=freq)
def pooled(ts, seed=1):
    """all usable worlds together, each weighing the same: this is what decides"""
    ts = [t for t in ts if t['verdict'] != 'TOO FEW']; r = np.random.default_rng(seed)
    if len(ts) < 2: return dict(verdict='TOO FEW', worlds=len(ts))
    q = []
    for i in range(4): b = np.mean([r.choice(t['draws'][i][1:], 2000) for t in ts], 0); q.append((float(np.mean([t['draws'][i][0] for t in ts])), *np.quantile(b, [.025, .975])))
    pe = np.mean([r.permutation(t['perm']) for t in ts], 0); p = (1 + np.sum(pe >= q[2][0])) / (len(pe) + 1); v = 'HELD' if q[0][1] > 0 and p < .05 else 'FAILED' if q[0][2] < 0 or (p >= .05 and q[2][2] < .1) else 'OPEN'
    return dict(verdict=v, worlds=len(ts), q=q, p=p)
def show_pooled(name, t):
    if 'q' not in t: print(f"{name:<26} TOO FEW ({t['worlds']} usable worlds)"); return
    print(f"{name:<26} {t['verdict']:<8} {t['worlds']} worlds together, one other minus ten home: flagged {{:+.2f}} [{{:+.2f}},{{:+.2f}}] | not flagged {{:+.2f}} [{{:+.2f}},{{:+.2f}}] | difference {{:+.2f}} [{{:+.2f}},{{:+.2f}}] p {t['p']:.3f} | flag minus rival {{:+.2f}} [{{:+.2f}},{{:+.2f}}]".format(*(x for q in t['q'] for x in q)), flush=True)
def show(name, t):
    if t['verdict'] == 'TOO FEW': print(f"{name:<26} TOO FEW   flagged {t['flagged']} pairs of kinds from {t['homes']} homes, not flagged {t['unflagged']}; connections per home {t['distinct']}", flush=True); return
    g = lambda k: '{:+.2f} [{:+.2f},{:+.2f}]'.format(*t['q'][k]); print(f"{name:<26} {t['verdict']:<8} flagged {t['flagged']} of {t['flagged'] + t['unflagged']} ({t['homes']} homes): one other minus ten home {g('F')}, worth {t['worthF']:.1f}, beats ten in {t['right']:.0%} | not flagged {g('U')}, worth {t['worthU']:.1f}, {t['wrong']:.0%} | difference {g('F-U')} p {t['p']:.3f} | rival worth {t['worthR']:.1f}, flag minus rival {g('F-R')}, overlap {t['overlap']:.0%}", flush=True)


def made_up(case, r, K=9, each=70, n_fun=22, listed=9):
    """traits decide where functions differ. 'listed': functions react to the listed traits; 'other': to traits nobody listed, spread over kinds independently; 'even': every kind has every trait equally often; 'weak': listed ones, but seldom fully missing; 'fewer': listed ones, fewer gaps; 'idle': the listed traits differ between kinds, but functions react to others that do not differ"""
    P = np.where(r.random((2 * listed, K)) < (.15 if case in ('fewer', 'idle') else .45), 0, r.uniform(.05, .9, (2 * listed, K)))
    if case == 'even': P[:] = r.uniform(.05, .5, 2 * listed)[:, None]
    if case == 'idle': P[listed:] = r.uniform(.05, .5, listed)[:, None]
    if case == 'weak': P = np.maximum(P, .03)
    kind = np.repeat(np.arange(K), each); A, B = (r.random((2 * listed, len(kind))) < P[:, kind] for _ in 'ab'); react = [set(r.choice(np.arange(listed) + (listed if case in ('other', 'idle') else 0), r.integers(1, 3), replace=False).tolist()) | {-1 - int(r.integers(0, 5))} for _ in range(n_fun)]
    rows, parts = [], []; val = r.integers(0, 50, (6, len(kind)))
    for f in range(n_fun):
        for g in [-1] + list(range(n_fun)):
            s = react[f] | (react[g] if g >= 0 else set()); core = sorted(-x for x in s if x < 0); row = val[core].sum(0) if core else val[0].copy()
            for t in sorted(x for x in s if x >= 0): row = np.where(B[t], row * 7 + 1000 * (t + 1), row)
            rows.append(row); parts.append((f, g))
    O, i = np.unique(np.array(rows), axis=0, return_index=True); S = r.dirichlet(np.ones(20), K); return O, kind, np.array(parts)[i], n_fun, A[:listed], kind, S
def job(case, k): return judge(*made_up(case, np.random.default_rng(500 + k), K=12), seed=k)


if __name__ == '__main__':
    from multiprocessing import Pool
    import mjudge
    cases = ('listed', 'fewer', 'weak', 'other', 'idle', 'even'); jobs = [(c, k) for c in cases for k in range(48)]
    with Pool(8) as P: res = P.starmap(mjudge.job, jobs, 4)
    for c in cases:
        T = [t for (a, _), t in zip(jobs, res) if a == c]; v = [t['verdict'] for t in T]; Q = [pooled(T[i:i + 4], i) for i in range(0, 48, 4)]; w = [q['verdict'] for q in Q]
        print(f'made-up, {c}: single worlds', {x: v.count(x) for x in dict.fromkeys(v)}, '| four together', {x: w.count(x) for x in dict.fromkeys(w)}); show('   for example', T[0]); show_pooled('   four together', Q[0])
