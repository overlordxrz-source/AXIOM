"""Uncounted development check: X12's SAVED networks, two different X12 families (spent) matched directly. No reference surface at test; `true` met it in training. python direct_x12.py SEED..."""
import sys, json, time; sys.path.insert(0, 'experiments/x14'); from test14 import *
sys.path.insert(0, 'experiments/x12/blind'); import blind as B; F = B.FAMILIES; K = list(F); M = ('true', 'none', 'same', 'told', 'shuf', 'met'); rec = []; t = time.time()
for s in map(int, sys.argv[1:]):
    torch.manual_seed(s); nets = {'untrained': E.Phi().eval()}; ids = E.rules(s, E.blind().RULES)[0][:10]
    for m in M: net = E.Phi(); net.load_state_dict(torch.load(f'results/X12/net/{s}_{m}.pt')[0]); nets[m] = net.eval()
    for i in range(12):
        for j in range(i): r = np.random.default_rng([s, 1410, i, j]); a, b = (i, j) if r.random() < .5 else (j, i); rec.append(dict(seed=s, a=K[a], b=K[b], r=task(Surf(F[K[a]], 'asym', r), Surf(F[K[b]], 'asym', r), 'asym', r, ids, nets)))
    print(s, round(time.time() - t), 's', flush=True)
json.dump(rec, open('results/X14/dev/direct_x12.json', 'w')); S = sorted({e['seed'] for e in rec}); g = lambda n, q: np.array([np.mean([e['r'][n][q] for e in rec if e['seed'] == s]) for s in S])
print(f'{"":14s} match  twin   acc   (mean over seeds {S}, {len(rec)} pairs)')
for n in rec[0]['r']: print(f'{n:14s}' + ''.join(f'{g(n, q).mean():6.1f}' for q in ('match', 'twin', 'acc')))
for n in ('none', 'none_c', 'same', 'same_c', 'told', 'untrained_c', 'gw', 'met'): print(f'true - {n:12s} match {np.round(g("true", "match") - g(n, "match"), 1)}  acc {np.round(g("true", "acc") - g(n, "acc"), 1)}')
