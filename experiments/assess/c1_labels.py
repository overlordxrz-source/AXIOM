"""C1. How many labelled pairs is the network's practice worth? Exploratory, spent X14 families, saved X14 `true` networks. python c1_labels.py SEED | sum
A label here is one matched pair of readings (the same item on both surfaces). Rival: plain kernel regression between raw readings from k pairs, no practice at all.
Forecast before running (6 seeds x 24 fresh pairs): the rival draws level with the network between 6 and 12 pairs on practised populations (.75) and between 2 and 6 on changed ones (.65); with 1 pair it is under 60 (.9)."""
import sys, json, numpy as np
KS = (1, 2, 4, 6, 8, 12, 16, 32)
if sys.argv[1] == 'sum':
    W = [json.load(open(f'results/ASSESS/c1_{s}.json')) for s in range(6)]; t = 2.571 / 6 ** .5; L = ['C1: 6 seeds x 24 fresh pairs per population, matching percentile (chance 50). +- 95% t over seeds']
    for p in ('practised', 'changed'):
        m = lambda k: np.array([np.mean([e[k] for e in w if e['p'] == p]) for w in W]); f = lambda d: f'{d.mean():.1f} +- {t * d.std(ddof=1):.1f}'; net = m('net'); C = np.stack([m(f'k{k}') for k in KS])
        L.append(f'{p}: network, no labels {f(net)} | regression with k pairs: ' + ', '.join(f'{k}: {f(c)}' for k, c in zip(KS, C)))
        x = []
        for s in range(6):
            j = next(i for i in range(len(KS)) if C[i, s] >= net[s]); a, b = np.log2(KS[j - 1]), np.log2(KS[j]); x.append(2 ** (a + (b - a) * (net[s] - C[j - 1, s]) / (C[j, s] - C[j - 1, s])))
        L.append(f'  level with the network at {np.mean(x):.1f} pairs (seeds {min(x):.1f} to {max(x):.1f})')
    open('results/ASSESS/c1.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L)); sys.exit()
src = open('experiments/ideas/i3_check.py').read().split('RHO, BETA, LAMS')[0]; exec(src)
rq = np.random.default_rng([2212, seed]); FA = fam('x14'); rec = []
for i, (a, b) in enumerate(pairs(FA, 24, rq)):
    for p, w in (('practised', 'asym'), ('changed', f'new{(i + seed) % 6}')):
        I, J = Face(FA[a], rq), Face(FA[b], rq); G = WORLD[w]; u, v, x, l = G(rq, 128), G(rq, 128), G(rq, 64), G(rq, 32); sI, sJ = I.stat(u), J.stat(v)
        A = phi(net, I.z(x, sI), I.z(u[:64], sI)); B = phi(net, J.z(x, sJ), J.z(v[:64], sJ)); e = dict(p=p, net=float(ranks(A, B).mean())); X, Y, LX, LY = I.z(x, sI), J.z(x, sJ), I.z(l, sI), J.z(l, sJ)
        for k in KS:
            q = 1e-2 if k < 4 else min((1e-3, 1e-2, 1e-1, 1.), key=lambda q: sum(((krr(np.delete(LX[:k], r, 0), np.delete(LY[:k], r, 0), LX[r:r + 1], q) - LY[r]) ** 2).sum() for r in range(k)))
            e[f'k{k}'] = float(ranks(krr(LX[:k], LY[:k], X, q), Y).mean())
        rec.append(e)
json.dump(rec, open(f'results/ASSESS/c1_{seed}.json', 'x'))
