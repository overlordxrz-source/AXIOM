"""X11 scorer, written before any counted run. Unit of inference: the seed (t interval). Within a seed each hidden kind counts once.
gain = accuracy of (learned description beside raw readings) minus the best conventional arm for that kind (chosen on the mean over seeds, which favours the control)."""
import os, sys, json, glob, numpy as np; sys.path.insert(0, 'experiments/x11'); from x11 import CONV, C; from scipy import stats
ROOM = json.load(open('experiments/x11/room.json')); SIM = json.load(open('results/X11/similar.json')); K = SIM['kinds']; ARMS = ('k1s', 'k1', 'k3', 'k6', 'k12', 'k12e', 'met'); FAM = slice(0, 8); NEW = slice(8, 12)
def load(seeds):
    D = {}
    for s in seeds:
        for f in glob.glob(f'{os.environ.get("X11_OUT", "results/X11")}/run_{s}_*.json'):
            d = json.load(open(f)); a = d['job'].split(':')[-1]
            for k, v in d['out'].items(): assert (s, a, k) not in D; D[s, a, k] = (np.array(v), d['trained_on'], d['names'])
    return D
def hw(v): return stats.t.ppf(.975, len(v) - 1) * np.std(v, ddof=1) / len(v) ** .5
def line(t, v): v = np.array(v); print(f'  {t:58s}{v.mean():+6.2f} +- {hw(v):.2f}  >0: {(v > 0).sum()}/{len(v)}  {v.round(1)}')
def main(seeds):
    D = load(seeds); n = D[seeds[0], 'met', K[0]][2]; assert len(D) == len(seeds) * 7 * 16, len(D)
    for s in seeds:                                  # every arm must have met identical tasks: the conventional arms agree exactly
        for k in K: r = [D[s, a, k][0][..., n.index('raw')] for a in ARMS]; assert all((x == r[0]).all() for x in r)
    def A(s, a, k, m, c, R): return D[s, a, k][0][:, R, c, n.index(m)].mean()
    def gains(c, R, arm='net+raw'):
        G = {}
        for k in K:
            b = max(CONV, key=lambda m: np.mean([A(s, 'met', k, m, c, R) for s in seeds]))
            for a in ARMS:
                for s in seeds: G[s, a, k] = A(s, a, k, arm, c, R) - A(s, a, k, b, c, R)
        return G
    V = {}
    for c, R, arm, kinds, t in [(1, FAM, 'net+raw', ROOM, 'PRIMARY: 16 answers, familiar rules, hidden kinds with room, description beside raw')] + [(1, FAM, 'net', ROOM, 'description alone'), (1, NEW, 'net+raw', ROOM, 'new rules'), (0, FAM, 'net+raw', ROOM, '4 answers'), (2, FAM, 'net+raw', ROOM, '64 answers'), (1, FAM, 'net+raw', K, 'all 16 kinds')]:
        G = gains(c, R, arm); M = {a: np.array([np.mean([G[s, a, k] for k in kinds]) for s in seeds]) for a in ARMS}; print('\n##', t)
        for a in ARMS: line(a, M[a])
        line('k12 - k1 (fixed compute)', M['k12'] - M['k1']); line('k12 - k1s (fixed exposure per kind)', M['k12'] - M['k1s']); line('k12e - k12 (endless kinds added, fixed compute)', M['k12e'] - M['k12']); line('slope per doubling of the number of kinds (k1, k3, k6, k12)', [np.polyfit(np.log2([1, 3, 6, 12]), [M[a][i] for a in ('k1', 'k3', 'k6', 'k12')], 1)[0] for i in range(len(seeds))])
        print('   share of the positive control reached by k12:', round(M['k12'].mean() / M['met'].mean(), 2)); V[t] = (M, G)
    M, G = next(iter(V.values())); d = M['k12'] - M['k1']; lo, hi = d.mean() - hw(d), d.mean() + hw(d); verdict = 'RISING' if lo > 0 and d.mean() >= 1 else 'FLAT within the margin' if hi < 1 else 'UNDECIDED'; print(f'\nVERDICT (registered rule): {verdict}; 95% interval of k12 - k1: {lo:+.2f} to {hi:+.2f}; positive control {M["met"].mean():+.2f}')
    print('\nby kind (16 answers, familiar rules), mean over seeds:'); [print(f'  {k:18s}', '  '.join(f'{a} {np.mean([G[s, a, k] for s in seeds]):+5.1f}' for a in ARMS), '  room' if k in ROOM else '') for k in K]
    S = np.array(SIM['sim']); P = []                 # look-alike control: does the gain follow the nearest trained kind rather than the number?
    for s in seeds:
        for k in ROOM:
            for a, q in (('k1', 1), ('k3', 3), ('k6', 6), ('k12', 12)): tr = D[s, a, k][1]; P.append([G[s, a, k], np.log2(q), max(S[K.index(t), K.index(k)] for t in tr), ROOM.index(k)])
    P = np.array(P); X = np.c_[P[:, 1], P[:, 2], np.eye(len(ROOM))[P[:, 3].astype(int)]]; w = np.linalg.lstsq(X, P[:, 0], rcond=None)[0]; w1 = np.linalg.lstsq(np.delete(X, 1, 1), P[:, 0], rcond=None)[0]; print(f'\nlook-alike control: gain per doubling {w1[0]:+.2f}; {w[0]:+.2f} once similarity of the nearest trained kind is held fixed (effect of similarity from 0 to 1: {w[1]:+.2f})')
    m = lambda a: M[a].mean(); pos = lambda v: int((v > 0).sum()) >= len(v) - 1; F = dict(Q1_rising=(verdict == 'RISING', .12), Q2_flat=(verdict.startswith('FLAT'), .65), Q3_k12_useful=(m('k12') >= 1 and pos(M['k12']), .12), Q4_endless_adds_half_point=(np.mean(M['k12e'] - M['k12']) >= .5 and pos(M['k12e'] - M['k12']), .25), Q5_positive_control=(m('met') >= 2 and pos(M['met']), .85), Q6_alone_rises=((lambda v: v.mean() >= 1 and pos(v))(V['description alone'][0]['k12'] - V['description alone'][0]['k1']), .75), Q7_best_arm_under_half_of_control=(max(m(a) for a in ARMS[:-1]) < .5 * m('met'), .85))
    print(); [print(q, bool(x), f'(p={p})') for q, (x, p) in F.items()]; print('Brier', round(float(np.mean([(p - x) ** 2 for x, p in F.values()])), 3))
if __name__ == '__main__': main([int(a) for a in sys.argv[1:]])
