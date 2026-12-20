"""Own check after the X12 review (exploratory): X12's saved networks and families, items from six generated populations unlike the practised one. python popcheck_x12.py SEED...
translate: X12's own measure (read-out and population fit both told the new population). direct: two families matched without any read-out."""
import sys, json, time; sys.path.insert(0, 'experiments/x14'); from test14 import *; from evaluate import task as t12, Reader
sys.path.insert(0, 'experiments/x12/blind'); import blind as B; F = B.FAMILIES; K = list(F); M = ('true', 'none', 'same', 'told'); out = []; t = time.time()
for s in map(int, sys.argv[1:]):
    torch.manual_seed(s); nets = {'untrained': E.Phi().eval()}; ids = E.rules(s, E.blind().RULES)[0][:10]
    for m in M: net = E.Phi(); net.load_state_dict(torch.load(f'results/X12/net/{s}_{m}.pt')[0]); nets[m] = net.eval()
    for w in ('asym', f'new{s}'):
        rng = np.random.default_rng([s, 1420]); pop = Pop(w, rng); RD = {m: Reader(nets[m], w, np.random.default_rng([s, 1421])) for m in nets}
        class NoBank: translate = staticmethod(lambda U, Z: (np.tile(pop.x[:1], (len(U), 1)) + 1e-3 * np.random.default_rng(0).normal(size=(len(U), 3)), [np.tile(pop.x[:1], (len(z), 1)) for z in Z]))
        for k in K:
            o = t12(F[k], w, np.random.default_rng([s, 1422, K.index(k)]), pop, ids, RD, NoBank, few=False); out.append(dict(seed=s, world=w[:3], what='translate', r={a: v[0] for (a, c), v in o.items() if c == 0}))
        for i in range(12): r = np.random.default_rng([s, 1423, i]); I, J = Surf(F[K[i]], w, r), Surf(F[K[(i + 1 + s) % 12]], w, r); o = task(I, J, w, r, ids, nets); out.append(dict(seed=s, world=w[:3], what='direct', r={a: v['match'] for a, v in o.items()}))
    print(s, round(time.time() - t), 's', flush=True)
json.dump(out, open('results/X14/dev/popcheck_x12.json', 'w')); S = sorted({e['seed'] for e in out}); print('gap of the new populations (best turn):', [round(float(WORLD[f'new{i}'].gap), 3) for i in S])
for q in ('translate', 'direct'):
    for w in ('asy', 'new'):
        g = lambda n: np.array([np.mean([e['r'][n] for e in out if e['seed'] == s and e['world'] == w and e['what'] == q]) for s in S]); top = lambda n: max((n, n + '_c'), key=lambda v: g(v).mean()); a, b = g(top('true')), g(top('none')); d = a - b; h = 2.571 * d.std(ddof=1) / len(d) ** .5
        print(q, w, {n: round(float(g(top(n)).mean()), 1) for n in nets}, {n: round(float(g(n).mean()), 1) for n in ('pca', 'ica', 'isomap', 'isomap_ica', 'gw')}, f'true - none {d.mean():+.1f} +- {h:.1f}', d.round(1))
