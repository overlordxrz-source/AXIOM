"""Near 8 (exploratory): is the hint of left7 real? Distance counted ONLY on the moves the machine asks for (unasked moves were filled with 0 on both sides, which flatters stored automata). Rivals: equally many random automata; random automata that are filled with 0 as often as stored ones. Same side (left/right) ignored, as in left7."""
import sys, numpy as np, collections; sys.path.insert(0, 'experiments/never'); import never as N
H, br, need, d, res = [], [], [], [], []; got = set()
for f in sys.argv[1:]:
    z = np.load(f); new = ~np.isin(z['branch'], list(got)); [a.append(z[k][new]) for a, k in ((br, 'branch'), (need, 'need'), (d, 'd'))]; got |= set(z['branch'].tolist())
br, need, d = map(np.concatenate, (br, need, d)); u = np.random.default_rng(3).permutation(np.unique(br)); tr = np.isin(br, u[:len(u) // 2]); L = np.load('scratch/never/left7.npz'); rng = np.random.default_rng(0)
for K in (5, 6):
    T = L['d'][L['need'] == K][:, :2 * K]; raw = np.unique(d[tr & (need == K)][:, :2 * K], axis=0); S = np.unique(np.where(raw < 0, 0, raw), axis=0); al = N.automata(K).astype(int); hole = (raw < 0).mean(0)
    dist = lambda A: [int(((A != t) & (t >= 0)).sum(1).min()) for t in T]; show = lambda x: dict(sorted(collections.Counter(x).items()))
    print(f'{K} classes: {len(T)} machines left, moves asked for {[(t >= 0).sum() for t in T][:12]}, stored {len(S)} of {len(al)} possible; share of unasked moves in stored {hole.mean():.2f}'); print('   nearest stored:', show(dist(S)))
    R = [al[rng.permutation(len(al))[:len(S)]] for _ in range(20)]; print('   random, mean over 20 draws, within 1 / within 2:', *(round(float(np.mean([np.mean(np.array(dist(r)) <= q) for r in R])), 2) for q in (1, 2)), '| stored:', *(round(float(np.mean(np.array(dist(S)) <= q)), 2) for q in (1, 2)))
    R = [np.where(rng.random((len(S), 2 * K)) < hole, 0, r) for r in R]; print('   random with zeros as often as stored:', *(round(float(np.mean([np.mean(np.array(dist(r)) <= q) for r in R])), 2) for q in (1, 2)))
