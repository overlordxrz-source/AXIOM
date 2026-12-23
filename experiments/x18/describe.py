"""X18: registered description (question 1, question 4, fusion) and a diagnosis of the failed control (post hoc: how much could ANY linear rule in these signals gain, fitted on the very problems it is judged on?)."""
import sys; sys.path.insert(0, 'experiments/x18'); from score import *
part, pre = sys.argv[1], sys.argv[2]; rec = 'results/X18/record.npz'; out = []; say = lambda s: (out.append(s), print(s, flush=True)); d = Data(rec, pre, 'clean'); one = lambda D, k: np.maximum.reduceat(D.P[:, k], D.ptr[:-1])
if part == 'room':
    c, s, l = one(d, 0), one(d, 1), one(d, 2); g = np.minimum(c, s) - l; t = np.log2(3)
    say(f'{d.n} problems. Typical bill alone: C {2 ** c.mean():.0f}, S {2 ** s.mean():.0f}, L {2 ** l.mean():.0f}. L against the better of C and S: at least 3 times cheaper {np.mean(g >= t):.1%}, at least 3 times dearer {np.mean(g <= -t):.1%}')
    for f, nm in enumerate(('numbers', 'sequences', 'maps')): m = d.fam == f; say(f'   {nm}: C {2 ** c[m].mean():.0f}, S {2 ** s[m].mean():.0f}, L {2 ** l[m].mean():.0f}; cheaper {np.mean(g[m] >= t):.1%}, dearer {np.mean(g[m] <= -t):.1%}')
    tr = track(d); T = d.bill(tr['family']); i = d.fu[:, 0].astype(int); fb = np.log2(d.fu[:, 1]); say(f'fusion rival on {len(i)} problems: typical bill {2 ** fb.mean():.0f}; best track record (same problems) {2 ** min(d.bill(tr[k])[i].mean() for k in ("all", "family", "recent")):.0f}')
    late = np.arange(d.n) >= 2 * d.n // 3
    for w in ('q16', 'q4', 'clean'): e = Data(rec, pre, w); te = track(e); say(f'last third, L built from {dict(q16="1/16", q4="1/4", clean="all")[w]} of earlier proofs: L alone {2 ** one(e, 2)[late].mean():.0f}, best track-record mixture {2 ** min(e.bill(te[k])[late].mean() for k in ("all", "family", "recent")):.0f}')
    say(f'last third, L built from none (= C) {2 ** c[late].mean():.0f}, S {2 ** s[late].mean():.0f}'); lr = d.reads; say(f'entries read per problem: small look {np.median(lr[:, 0]):.0f}, full reading {np.median(lr[:, 1]):.0f} (median), {lr[:, 1].mean():.0f} (mean)')
if part == 'diag':
    tr = track(d); s = np.arange(d.n) >= 2000; T = min((d.bill(tr[k]) for k in ('all', 'family', 'recent')), key=lambda b: b[s].mean()); idx = np.where(s)[0]
    for nm, start in (('from the track record', tr['start']), ('from equal shares', np.full((d.n, 3), 1 / 3))):
        for t in 'abc':
            Z = d.Z[:, TIER[t]]; X = np.clip((Z - Z[s].mean(0)) / (Z[s].std(0) + 1e-9), -3, 3); X = np.c_[X, np.ones(d.n)]; B = fit(d, idx, start, X, lam=1e-4); w = soft(raw(start) + X @ B.T); say(f'fitted and judged on the same problems, {nm}, signals {t}: gain {(T - d.bill(w))[s].mean():+.3f} doublings; foresight {(T - d.G.min(1))[s].mean():.3f}')
open(f'results/X18/{part}.txt', 'w').write('\n'.join(out) + '\n')
