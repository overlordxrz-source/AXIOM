"""Gate C reading, rule in GATE_C.md. gate_c.py X18_PLACES MATCH_PREFIX FAMILY"""
import sys, glob; sys.path.insert(0, 'experiments/x18'); from score import *
d = Data('results/X18/record.npz', sys.argv[1], 'clean'); g = int(sys.argv[3]); fs = sorted(glob.glob(f'{sys.argv[2]}_{g}_*.npz')); W = [np.load(f) for f in fs]; pos = {int(i): k for k, i in enumerate(d.ids)}; out = []; say = lambda s: (out.append(s), print(s, flush=True))
ids = np.concatenate([w['ids'] for w in W]); ex = np.concatenate([w['exact'] for w in W]); k = np.array([pos[int(i)] for i in ids]); idx = np.concatenate([np.arange(d.ptr[a], d.ptr[a + 1]) for a in k]); ln = d.ptr[k + 1] - d.ptr[k]; st = np.r_[0, np.cumsum(ln)][:-1]; A = d.P[idx]; Z = {m: np.log2(np.concatenate([w[m] for w in W])) for m in ('M', 'same', 'wrong', 'other')}; assert all(len(z) == len(A) for z in Z.values()); fl = d.file[k]
def last(cols): return np.maximum.reduceat((np.stack(cols, 1) + np.log2(len(cols))).min(1), st)
base = last([A[:, 0], A[:, 1], A[:, 2]]); dup = last([A[:, 0], A[:, 1], A[:, 2], A[:, 2]]); say(f'{["numbers", "sequences", "maps"][g]}: {len(ids)} problems, {ex.mean():.0%} with a theorem of exactly the same build before')
for m in (16, 32, 64):
    ok = lambda b: b <= np.log2(m) + 1e-9; B = ok(base); line = f'first {m}: C, S, L {B.mean():.1%}'
    for nm, z in Z.items():
        F = ok(last([A[:, 0], A[:, 1], A[:, 2], z])); e = F * 1. - B; lo, hi = boot(e, fl); line += f'; with {nm} {F.mean():.1%} ({e.mean():+.1%} [{lo:+.1%}, {hi:+.1%}])'
    say(line); F = ok(last([A[:, 0], A[:, 1], A[:, 2], Z['M']])) * 1. - B; Q = ok(last([A[:, 0], A[:, 1], A[:, 2], Z['other']])) * 1. - B; say(f'    alone: M {ok(np.maximum.reduceat(Z["M"], st)).mean():.1%}, same {ok(np.maximum.reduceat(Z["same"], st)).mean():.1%}, wrong {ok(np.maximum.reduceat(Z["wrong"], st)).mean():.1%}, other fields {ok(np.maximum.reduceat(Z["other"], st)).mean():.1%}, L {ok(np.maximum.reduceat(A[:, 2], st)).mean():.1%}; gain of M with the same build seen before {F[ex].mean():+.1%}, not seen {F[~ex].mean():+.1%}; of other fields {Q[ex].mean():+.1%}, {Q[~ex].mean():+.1%}')
exo = np.concatenate([w['exo'] for w in W]) if 'exo' in W[0].files else None
def two(e, s, B=1000, rng=np.random.default_rng(3)):   # difference of means between problems with and without the sign, files resampled
    f, q = np.unique(fl, return_inverse=True); a, b, c, h = (np.bincount(q, x) for x in (e * s, s * 1., e * ~s, ~s * 1.)); r = rng.integers(0, len(f), (B, len(f))); v = a[r].sum(1) / b[r].sum(1) - c[r].sum(1) / h[r].sum(1); return np.percentile(v, [2.5, 97.5])
for m in (16, 32, 64):
    ok = lambda b: b <= np.log2(m) + 1e-9
    for nm, sg in (('M', ex), ('other', exo)):
        if sg is None or not sg.any(): continue
        e = ok(last([A[:, 0], A[:, 1], A[:, 2], Z[nm]])) * 1. - ok(base); r = e * sg; a, b = two(e, sg); lo, hi = boot(r, fl); l2, h2 = boot(e[sg], fl[sg]); say(f'SIGN first {m}, {nm}: sign present in {sg.mean():.0%}; gain with sign {e[sg].mean():+.1%} [{l2:+.1%}, {h2:+.1%}], without {e[~sg].mean():+.1%}, difference {e[sg].mean() - e[~sg].mean():+.1%} [{a:+.1%}, {b:+.1%}]; rule "use only with the sign" {r.mean():+.1%} [{lo:+.1%}, {hi:+.1%}]')
say('typical last place in the mixture: C, S, L ' + f'{2 ** base.mean():.0f}; ' + ', '.join(f'with {nm} {2 ** last([A[:, 0], A[:, 1], A[:, 2], z]).mean():.0f}' for nm, z in Z.items()))
open(f'results/LOOP3/gate_c_{g}.txt', 'w').write('\n'.join(out) + '\n')
