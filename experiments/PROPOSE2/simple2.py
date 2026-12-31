"""PROPOSE2: simple rules suggested by what the learner does (what.log): put off the terms with z, or weigh success and depth against price. No training. Practice worlds only."""
from learner2 import *
def tiered(tier, score='sd', prior=(1, 2)):
    def order(w, r):
        tr, hi = np.zeros(NB), np.zeros(NB); done = np.zeros(T, bool); z = r.random(len(MAIN)); tie = tier[MAIN].astype(float); B_ = BARE[MAIN]; a, b = LP[MAIN], RP[MAIN]
        while True:
            seen = np.zeros(T, bool); seen[list(w.seen)] = True; live = np.flatnonzero(~done[MAIN] & ~seen[w.cls[MAIN]])
            if not len(live): return
            s = (hi + prior[0]) / (tr + prior[1]); d = np.minimum(w.depth[a], w.depth[b]) + 1.
            v = s[B_] * d if score == 'sd' else s[B_] if score == 's' else s[B_] / (1 + (~(w.depth[a] > 0)) * 1. + (~(w.depth[b] > 0)) * 1.)
            i = live[np.lexsort((z[live], -v[live], tie[live]))[0]]; t = int(MAIN[i]); k = len(w.laws); yield t; done[t] = True; tr[BARE[t]] += 1; hi[BARE[t]] += len(w.laws) > k
    return order
one = (LET == 1); nf = (~FIRST).astype(int)
TI = {'S again (size, z, one letter)': SIZE * 4 + HASZ * 2 + one, 'z last, then size, one letter': HASZ * 20 + SIZE * 2 + one, 'z last, then size': HASZ * 20 + SIZE, 'z last, sizes 1 then 2+3 mixed': HASZ * 20 + (SIZE > 1), 'z after size 3, one-letter first': HASZ * 20 + SIZE * 2 + ~one}
R2 = {**{k: tiered(v) for k, v in TI.items()}, 'z last, then size, one letter; success only': tiered(TI['z last, then size, one letter'], 's')}
def one_(s): w = Mended(s); return [bill_m(w, RM['queue, success x deepest parts'])] + [bill_m(w, f) for f in R2.values()]
if __name__ == '__main__':
    with Pool(4) as P: B = np.array(P.map(one_, range(int(sys.argv[1]), int(sys.argv[2])), 2), float)
    r = np.random.default_rng(0).integers(0, len(B), (4000, len(B)))
    for i, k in enumerate(R2): d = B[r, i + 1].sum(1) / B[r, 0].sum(1); print(f'{k:<46} {B[:, i + 1].sum() / B[:, 0].sum():.3f} [{np.quantile(d, .025):.3f}, {np.quantile(d, .975):.3f}] of S; not finished {np.isinf(B[:, i + 1]).sum()}')
