"""X18 scorer. Policies for the shares of three stores (C contents, S resemblance, L relationships), chronological: everything fitted at problem t uses problems before t only.
Bill of a problem: tries until the LAST needed fact is found; place = min over stores of place / share. Doublings = log2 of the bill.
Usage: score.py RECORD.npz PLACES_PREFIX WORLD [MIN_HISTORY] ; prints a table, returns arrays when imported."""
import sys, glob, itertools, numpy as np; from scipy.optimize import minimize
FL = .01; GR = np.array([(a, b, 20 - a - b) for a in range(21) for b in range(21 - a)]) / 20; GR = (GR + FL) / (GR + FL).sum(1, keepdims=True)
SIG = ['symbols', 'share new', 'rarest', 'store size', 'file so far', 'look: found', 'look: resemblance', 'look: agreement', 'best neighbour', 'tenth', 'effective number', 'agreement', 'top share', 'S best', 'S tenth', 'overlap L,S', 'L resembles']
TIER = dict(a=list(range(5)), b=list(range(8)), c=list(range(17)))
class Data:
    def __init__(s, rec, pre, world):
        R = np.load(rec); W = [np.load(f) for f in sorted(glob.glob(pre + '_[0-9]*.npz'))]; ids = np.concatenate([w['ids'] for w in W]); pp = np.concatenate([w['pp'] for w in W]); o = np.argsort(ids); st = np.cumsum(np.r_[0, pp]); s.ids = ids[o]; pick = np.concatenate([np.arange(st[k], st[k + 1]) for k in o]); s.n = len(ids)
        s.P = np.log2(np.stack([np.concatenate([w[k] for w in W])[pick] for k in ('C', 'S', f'L_{world}')], 1)); s.ptr = np.cumsum(np.r_[0, pp[o]]); s.own = np.repeat(np.arange(s.n), pp[o])
        s.Z = np.concatenate([np.concatenate([w['A'], w[f'B_{world}']], 1) for w in W])[o]; s.fam = R['fam'][s.ids]; s.file = R['mod'][s.ids]; s.same = R['samename'][s.ids]; s.bad = np.concatenate([w['badfile'] for w in W])[o]; s.badw = np.concatenate([w['BS'] for w in W])[o]; s.reads = np.concatenate([w['RD'] for w in W])[o]
        base = np.cumsum(np.r_[0, [len(w['ids']) for w in W]]); inv = np.empty(s.n, int); inv[o] = np.arange(s.n); s.fu = np.concatenate([np.c_[inv[(w['FU'][:, 0] + b).astype(int)], w['FU'][:, 1]] for w, b in zip(W, base[:-1])]) if len(W) else None
        s.G = np.stack([np.maximum.reduceat((s.P - np.log2(g)).min(1), s.ptr[:-1]) for g in GR], 1)   # bills on the grid of fixed shares
    def bill(s, w):   # w: n x 3
        return np.maximum.reduceat((s.P - np.log2(w)[s.own]).min(1), s.ptr[:-1])
def soft(b): e = np.exp(b - b.max(1, keepdims=True)); w = e / e.sum(1, keepdims=True); return (w + FL) / (1 + 3 * FL)
def raw(w): return np.log(np.maximum(w * (1 + 3 * FL) - FL, .002))   # undoes the floor, so that zero slopes give back the track record's shares (first version applied the floor twice and lost 2%)
def fit(d, idx, w0, Z, lam=.02):
    m = np.concatenate([np.arange(d.ptr[i], d.ptr[i + 1]) for i in idx]); own = np.repeat(np.arange(len(idx)), np.diff(d.ptr)[idx]); st = np.r_[0, np.cumsum(np.diff(d.ptr)[idx])][:-1]; P = d.P[m]; X = Z[idx]; L0 = raw(w0[idx]); k = X.shape[1]; n = len(idx)
    def f(v):
        B = v.reshape(3, k); w = soft(L0 + X @ B.T); T = P - np.log2(w)[own]; a = T.argmin(1); t = T[np.arange(len(T)), a]; mx = np.maximum.reduceat(t, st); hit = np.where(t >= mx[own] - 1e-12)[0]; _, fi = np.unique(own[hit], return_index=True); h = hit[fi]; aa = a[h]
        e = (w * (1 + 3 * FL) - FL); g = np.zeros((n, 3)); r = np.arange(n); c = -e[r, aa] / (w[r, aa] * (1 + 3 * FL) * np.log(2)); g = -c[:, None] * e; g[r, aa] += c
        return mx.mean() + lam * (v ** 2).sum(), ((g.T @ X) / n).ravel() + 2 * lam * v
    return minimize(f, np.zeros(3 * k), jac=True, method='L-BFGS-B', options=dict(maxiter=60)).x.reshape(3, k)
def track(d, step=250):   # best fixed shares so far: all earlier, same family, last 30; and the variant that did best so far
    n = d.n; out = {k: np.full((n, 3), 1 / 3) for k in ('all', 'family', 'recent')}; cs = np.cumsum(d.G, 0)
    for t in range(0, n, 50):
        e = slice(t, min(t + 50, n)); 
        if t >= 50: out['all'][e] = GR[cs[t - 1].argmin()]
        for g in range(3):
            i = np.arange(t, min(t + 50, n)); i = i[d.fam[i] == g]; h = np.where(d.fam[:t] == g)[0]
            if len(i): out['family'][i] = GR[d.G[h].mean(0).argmin()] if len(h) >= 50 else out['all'][i]
    for t in range(30, n): out['recent'][t] = GR[d.G[t - 30:t].mean(0).argmin()]
    b = np.stack([d.bill(out[k]) for k in ('all', 'family', 'recent')], 1); c = np.r_[np.zeros((1, 3)), np.cumsum(b, 0)[:-1]]; pick = c.argmin(1); out['start'] = np.stack([out[k] for k in ('all', 'family', 'recent')], 1)[np.arange(n), pick]; return out
def recog(d, w0, cols, who, step=500, MIN=1000, Z=None, coef=False):   # who: 'other' families only, 'same' family only, 'all'
    Zr = (d.Z if Z is None else Z)[:, cols]; w = w0.copy(); used = np.zeros(d.n, bool); co = []
    for t in range(0, d.n, step):
        e = np.arange(t, min(t + step, d.n))
        for g in range(3):
            i = e[d.fam[e] == g]; h = np.arange(t); h = h[d.fam[h] != g] if who == 'other' else h[d.fam[h] == g] if who == 'same' else h
            if not len(i) or len(h) < MIN: continue
            h = h[-6000:]; mu, sd = Zr[h].mean(0), Zr[h].std(0) + 1e-9; X = np.clip((Zr - mu) / sd, -3, 3); B = fit(d, h, w0, X); w[i] = soft(raw(w0[i]) + X[i] @ B.T); used[i] = True; co.append((g, B))
    return (w, used, co) if coef else (w, used)
def boot(x, file, B=1000, rng=np.random.default_rng(1)):
    f, k = np.unique(file, return_inverse=True); s = np.bincount(k, x); c = np.bincount(k); r = rng.integers(0, len(f), (B, len(f))); v = s[r].sum(1) / c[r].sum(1); return np.percentile(v, [2.5, 97.5])
def shuffle(d, how, rng=np.random.default_rng(2)):
    key = d.fam if how == 'family' else d.file; Z = d.Z.copy()
    for g in np.unique(key): i = np.where(key == g)[0]; Z[i] = d.Z[rng.permutation(i)]
    return Z
def run(d, MIN=1000, say=print, tiers='abc', extra=True):
    tr = track(d); eq = np.full((d.n, 3), 1 / 3); W = {'equal': eq, **{'track ' + k: tr[k] for k in ('all', 'family', 'recent')}}; w0 = tr['start']; use = None
    for t in tiers:
        W['recogniser ' + t], u = recog(d, w0, TIER[t], 'other', MIN=MIN); use = u
        if extra: W['same-family ' + t] = recog(d, w0, TIER[t], 'same', MIN=min(MIN, 500))[0]
    if extra: W['signals exchanged in family'] = recog(d, w0, TIER['c'], 'other', MIN=MIN, Z=shuffle(d, 'family'))[0]; W['signals exchanged in file'] = recog(d, w0, TIER['c'], 'other', MIN=MIN, Z=shuffle(d, 'file'))[0]
    B = {k: d.bill(w) for k, w in W.items()}; B['C and S only'] = None
    cs = np.cumsum(d.G[:, GR[:, 2] < FL / (1 + 3 * FL) + 1e-9], 0); g2 = GR[GR[:, 2] < FL / (1 + 3 * FL) + 1e-9]; w2 = np.full((d.n, 3), 1 / 3)
    for t in range(50, d.n, 50): w2[t:t + 50] = g2[cs[t - 1].argmin()]
    B['C and S only'] = d.bill(w2); B['foresight'] = d.G.min(1); s = use; best = min(('track all', 'track family', 'track recent'), key=lambda k: B[k][s].mean()); T = B[best]; room = (T - B['foresight'])[s].mean()
    say(f'{s.sum()} of {d.n} problems scored; best track record: {best}; room for foresight {room:.3f} doublings ({1 - 2 ** -room:.0%} of the typical bill)')
    eqs = lambda b: float(np.sort(2 ** b)[:int(.8 * len(b))].sum() / .8 / len(b))
    for k, b in B.items():
        g = (T - b); lo, hi = boot(g[s], d.file[s]); pf = [g[s & (d.fam == f)].mean() if (s & (d.fam == f)).any() else np.nan for f in range(3)]
        say(f'{k:30s} typical bill {2 ** b[s].mean():8.1f}  gain over track record {g[s].mean():+.3f} [{lo:+.3f}, {hi:+.3f}] = {g[s].mean() / room:+.0%} of room; families {pf[0]:+.3f} {pf[1]:+.3f} {pf[2]:+.3f}; total at equal success x{eqs(T[s]) / eqs(b[s]):.2f}')
    return dict(W=W, B=B, use=s, best=best, room=room, T=T)
if __name__ == '__main__': run(Data(*sys.argv[1:4]), MIN=int(sys.argv[4]) if len(sys.argv) > 4 else 1000)
