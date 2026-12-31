# points 5 and 6: rebuild the file list exactly as races.py does; shared content among files; arithmetic behind sort and repeat. Prints no file names.
import os, sys, hashlib, time, zlib
sys.path.insert(0, 'experiments/CLOSECALL1'); sys.path.insert(0, 'experiments/SWITCH1')
import numpy as np, races as Z
from multiprocessing import Pool
def one(a):
    f, p = a
    try: raw = open(p, 'rb').read(8_000_000)
    except OSError: return None
    if len(raw) < 20000: return None
    r = np.random.default_rng(int(hashlib.sha256(os.path.basename(p).lower().encode()).hexdigest()[:12], 16)); at = r.integers(0, len(raw) - 512, 204)
    P = [raw[o:o + 512] for o in at]
    # content marks: 32-byte windows chosen by a rolling rule (position free), only windows with some variety
    z = np.frombuffer(raw, np.uint8).astype(np.uint64); h = np.zeros(len(z) - 31, np.uint64)
    for k in range(32): h = h * np.uint64(1099511628211) + z[k:len(z) - 31 + k] + np.uint64(1)
    m = h * np.uint64(0x9E3779B97F4A7C15); q = np.flatnonzero((m >> np.uint64(57)) == 0); q = q[[len(set(raw[i:i + 32])) > 5 for i in q]] if len(q) else q; s = np.unique(h[q])
    if len(s) > 3000: s = np.sort(s * np.uint64(0xD6E8FEB86659FD93))[:3000]; big = 1
    else: s = np.sort(s * np.uint64(0xD6E8FEB86659FD93)); big = 0
    A = []                                                 # per piece: equal pairs among the 256 numbers; share of commonest letter
    for b in P[:200:10]:
        c = np.unique(np.frombuffer(b, '<u2'), return_counts=True)[1]; A.append(((c * (c - 1) / 2).sum(), np.bincount(np.frombuffer(b, np.uint8)).max() / 512))
    return f, hashlib.sha256(raw).hexdigest(), s, len(raw), np.array(A), Z.traits(P[200:])
if __name__ == '__main__':
    t0 = time.time(); S = Z.SETS['deciding']; back = {e: f for f, es in S.items() for e in es}; L = {}
    for R in Z.ROOTS:
        for d, ds, fs in os.walk(R):
            if any(s in d.lower() for s in Z.SKIP): ds[:] = []; continue
            for n in fs:
                e = os.path.splitext(n)[1].lower()
                if e in back: L.setdefault(back[e], {}).setdefault(hashlib.sha256(('c' + n.lower()).encode()).hexdigest(), os.path.join(d, n))
    jobs = [(f, p) for f, m in sorted(L.items()) for _, p in [(h, m[h]) for h in sorted(m) if 20000 <= os.path.getsize(m[h]) < 8e6][:Z.CAP + 30]]
    with Pool(6) as P: got = [g for g in P.imap(one, jobs, 4) if g]
    seen, n, keep = set(), {}, []
    for g in got:
        if g[1] in seen or n.get(g[0], 0) >= Z.CAP: continue
        seen.add(g[1]); n[g[0]] = n.get(g[0], 0) + 1; keep.append(g)
    z = np.load('results/CLOSECALL1/deciding.npz'); f = np.array([g[0] for g in keep]); same = len(f) == len(z['field']) and (f == z['field']).all() and np.allclose(np.stack([g[5] for g in keep]), z['t'][:, :24])
    print('files', len(f), 'rebuilt list equals deciding.npz (kinds and traits):', same, flush=True); F = np.unique(f)
    own = {}
    for i, g in enumerate(keep):
        for m in g[2].tolist(): own.setdefault(m, []).append(i)
    C = np.zeros((len(f), len(f)), int)
    for m, k in own.items():
        if 1 < len(k) <= 200: k = np.array(k); C[k[:, None], k] += 1
    nm = np.array([len(g[2]) for g in keep]); np.fill_diagonal(C, 0); sh = C / np.maximum(nm, 1)[:, None]; sam = f[:, None] == f[None]
    a = np.where(sam, sh, 0).max(1); b = np.where(sam, 0, sh).max(1)
    print('share of a file\'s content marks found in its closest other file (share of files above one half): same kind / other kind')
    for g in F: k = f == g; print(f'  {g:14s} {np.mean(a[k] > .5):.2f} / {np.mean(b[k] > .5):.2f}   median {np.median(a[k]):.2f} / {np.median(b[k]):.2f}   median size {np.median([keep[i][3] for i in np.flatnonzero(k)]):.0f}')
    if same:
        x = z['x'][:, :200:10]; T = np.stack([g[4] for g in keep]); w = np.concatenate([np.full(x.shape[1], 1 / (f == g).sum()) for g in f]); inv, rep, eq, top = x[:, :, 1].ravel(), x[:, :, 5].ravel(), T[:, :, 0].ravel(), T[:, :, 1].ravel()
        from scipy.stats import spearmanr
        def med(v): o = np.argsort(v); return v[o][np.searchsorted(np.cumsum(w[o]), w.sum() / 2)]
        ag = lambda u, v: max(np.sum(w * ((u > med(u)) == (v > med(v)))), np.sum(w * ((u > med(u)) != (v > med(v))))) / w.sum()
        print('pieces: moves against (unequal pairs)/2: Spearman', spearmanr(inv, (32640 - eq) / 2)[0].round(2), 'same winner', ag(inv, -eq).round(2)); print('pieces: first repeat against equal pairs:', spearmanr(rep, eq)[0].round(2), 'same winner', ag(rep, eq).round(2)); print('pieces: sort and repeat same winner', ag(inv, rep).round(2)); print('commonest letter alone: same winner in sort', ag(inv, top).round(2), 'in repeat', ag(rep, top).round(2))
        np.savez(sys.argv[1], a=a, C=C.astype(np.int32), nm=nm)
    print(round(time.time() - t0), 's')
