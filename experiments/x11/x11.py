"""X11 engine: does help on a HIDDEN kind of surface grow with the number of other kinds trained on? A new instance is made at every draw, so instances
cannot be memorised. Network, loss, fixed learner and arms are the X10 ones, unchanged."""
import sys, time, numpy as np, torch
sys.path.insert(0, 'experiments/x11'); from kinds import E, KINDS, endless
CONV = ('raw', 'kernel', 'kernel_wide', 'pca_expert'); C = (4, 16, 64)
class Bank:
    """looks like a list of instances to E.train, but makes a new one at every draw: first a kind (equal chance), then the instance"""
    def __init__(s, makers, rng): s.m, s.rng, s.n = makers, rng, len(makers)
    def __len__(s): return s.n
    def __getitem__(s, k): return E.Inst(s.m[k](s.rng), s.rng)
def train(seed, tag, names, keys, steps, half_endless=False):
    M = [KINDS[k] for k in names]; M = M + [endless] * len(M) if half_endless else M
    return E.train(1000 * seed + tag, Bank(M, np.random.default_rng([seed, tag, 1100])), keys, steps)
def evaluate(seed, kinds, nets, rules, ninst, log=None):
    """accuracy [inst, rule, c, arm] for each kind; the tasks depend on (seed, kind) only, so all networks meet the same ones"""
    out, names = {}, None
    for k in kinds:
        rng = np.random.default_rng([seed, 1101, list(KINDS).index(k)]); res = np.zeros((ninst, len(rules), len(C)), object)
        for j in range(ninst):
            I = E.Inst(KINDS[k](rng), rng)
            for i, key in enumerate(rules):
                n = 64 + E.NQ; a, b = E.X(rng, n), E.X(rng, n); y = (key(a) < key(b)).astype(float); F = E.arms(I, nets, I, np.concatenate([a, b])); F.pop('many4_wrongctx', None)
                for q, c in enumerate(C): S = {m: E.fixed(f[:c] - f[n:n + c], f[64:n] - f[n + 64:], y[:c]) for m, f in F.items()}; names = list(S); res[j, i, q] = [100 * np.mean(np.where(v == 0, .5, (v > 0) == (y[64:] > .5))) for v in S.values()]
        out[k] = np.array(res.tolist())
    return names, out
