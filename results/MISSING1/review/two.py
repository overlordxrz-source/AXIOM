"""pairs and bits are the same places in the same files: count them as one material beside phrases. Functions and types redrawn (types jointly), 600 draws."""
from own import *
W = {w: World(w) for w in WS}; r = np.random.default_rng(3); types = sorted({k for s in W.values() for k in s.ks}); o = []; hold = []
FG = {w: [s.gain()] + [s.gain(r.multinomial(s.nf, np.ones(s.nf) / s.nf).astype(float)) for _ in range(150)] for w, s in W.items()}
for b in range(601):
    c = np.ones(len(types)) if b == 0 else r.multinomial(len(types), np.ones(len(types)) / len(types)); q = {}; z = {}
    for w, s in W.items():
        cc = np.array([c[types.index(k)] for k in s.ks]); ww = np.outer(cc, cc); G = FG[w][0 if b == 0 else r.integers(1, 151)]; F = s.flags(); f, u = [(G * M * ww).sum() / max((M * ww).sum(), 1e-9) if (M * ww).sum() else np.nan for M in (F, s.off & ~F)]; q[w] = f, f - u
        if w != 'phrases': N = F & ~(s.fam[:, None] & ~s.fam[None]); z[w] = (G * N * ww).sum() / (N * ww).sum() if (N * ww).sum() else np.nan
    o.append(((np.array(q['pairs']) + q['bits']) / 2 + q['phrases']) / 2); hold.append(np.mean(list(z.values())))
o = np.array(o); sh = lambda v: f'{v[0]:+.2f} [{np.nanquantile(v[1:], .025):+.2f}, {np.nanquantile(v[1:], .975):+.2f}]'
print('two materials: flagged', sh(o[:, 0]), 'difference', sh(o[:, 1])); print('flagged pairs of kinds outside text->binary, pairs and bits:', sh(np.array(hold)))
