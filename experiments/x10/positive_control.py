"""POST HOC DIAGNOSTIC, own repeat of the reviewer's positive control (REVIEW_X10.md, G) with separate code and seeds 2 and 3. NOT a candidate method; nothing is tuned on it.
Question: can this architecture and test path gain on the blind kinds at all, once it has met those kinds?
`met`: 16,000 steps on 16 instances of each blind kind. `x10`: the same on the training kinds. Both tested on NEW instances of the blind kinds, fresh items, 16 answers.
Forecast before running: met+raw beats the best conventional arm by >= 2 points in both seeds and both rule sets, p = .80; x10+raw is within 1 point of it, p = .85.
If the first fails, the zero on new surfaces could be a fault of the test path and claim 2 must be weakened."""
import sys, numpy as np; sys.path.insert(0, 'experiments/x10'); import x10 as E
from score_x10 import NEAR
def main(seed, steps):
    b = E.blind(); rng = np.random.default_rng([seed, 940]); _, fam, _, _ = E.rules(seed, b.RULES); mk = lambda F, k: E.Inst(F[k](rng), rng); nets = {}
    for n, F in (('met', b.FORMATS), ('x10', E.KINDS)): nets[n], _, sec, tr = E.train(seed, [mk(F, k) for k in F for _ in range(16)], fam, steps); print(seed, n, round(sec), 's', round(tr, 4), flush=True)
    R = {'familiar rules': fam[:10], 'unfamiliar rules': [r for k, r in b.RULES.items() if k not in NEAR]}; res = {}
    for f in b.FORMATS:
        for _ in range(2):
            I = mk(b.FORMATS, f)
            for s, K in R.items():
                for key in K:
                    n = 216; a, c = E.X(rng, n), E.X(rng, n); y = (key(a) < key(c)).astype(float); F = E.arms(I, nets, I, np.concatenate([a, c]))
                    for k, v in F.items(): p = E.fixed(v[:16] - v[n:n + 16], v[16:n] - v[n + 16:], y[:16]); res.setdefault((s, k), {}).setdefault(f, []).append(100 * np.mean((p > 0) == (y[16:] > .5)))
    for s in R:
        m = lambda k: np.mean([np.mean(v) for v in res[s, k].values()]); C = ('raw', 'kernel', 'kernel_wide', 'pca_expert'); best = max(C, key=m); print(f'seed {seed} {s:17s} best {best} {m(best):.1f} | raw {m("raw"):.1f} | met+raw {m("met+raw"):.1f} ({m("met+raw") - m(best):+.1f}) | x10+raw {m("x10+raw"):.1f} ({m("x10+raw") - m(best):+.1f}) | told_x {m("told_x"):.1f}')
        print('   met+raw - raw by kind:', {f: round(float(np.mean(res[s, 'met+raw'][f]) - np.mean(res[s, 'raw'][f])), 1) for f in b.FORMATS})
main(int(sys.argv[1]), int(sys.argv[2]))
