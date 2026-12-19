"""POST HOC, 12 seeds. (1) Does the network fit its own training problems? (2) Is the gain on familiar formats carried by one kind?
Control here is kernel_wide and raw, whichever is better over the rows compared (kinds), fixed across seeds."""
import sys, collections, numpy as np; sys.path.insert(0, 'experiments/x10'); import score_x10 as S
R = S.load(sys.argv[1:]); n = R[0]['names']; a = lambda d, q, k: 100 * d['ok'][q][:, n.index(k)].mean(); st = lambda v: f'{np.mean(v):+6.2f} +- {S.hw(v):.2f} ({int(np.sum(np.array(v) > 0))}/{len(v)})'
print('(1) familiar rules, familiar formats: accuracy'); A = ('raw', 'many4', 'many4+raw', 'few4', 'told_x', 'mem_many', 'mem_many_told'); print('  answers ' + ''.join(f'{k:>15s}' for k in A))
for c in (4, 16, 64): print(f'  {c:7d} ' + ''.join(f'{np.mean([a(d, (d["S"] == "familiar") & (d["F"] == "familiar") & (d["c"] == c), k) for d in R]):15.1f}' for k in A))
for s in ('familiar', 'unfamiliar'):
    print(f'(2) {s} rules, familiar formats, 16 answers, by kind (one value per seed that drew the kind)'); D = collections.defaultdict(list)
    for d in R:
        for h, k in enumerate(d['meta']['few']): q = (d['S'] == s) & (d['F'] == 'familiar') & (d['c'] == 16) & (d['j'] // 4 == h); D[k].append([a(d, q, x) for x in ('many4+raw', 'raw', 'kernel_wide', 'pca_expert', 'told_x')])
    for k, v in sorted(D.items(), key=lambda t: -len(t[1])): v = np.array(v); b = 1 + int(np.argmax(v[:, 1:4].mean(0))); print(f'  {k:8s} n={len(v)}  best {("raw", "kernel_wide", "pca_expert")[b - 1]:12s} {v[:, b].mean():5.1f}  gain {np.mean(v[:, 0] - v[:, b]):+5.1f} {np.round(v[:, 0] - v[:, b], 1).tolist()}  headroom {np.mean(v[:, 4] - v[:, b]):+5.1f}')
    for t, ok in (('all kinds', lambda k: True), ('without decay', lambda k: k != 'decay'), ('without decay and quad', lambda k: k not in ('decay', 'quad'))):
        V = []
        for d in R:
            q = np.isin(d['j'] // 4, [h for h, k in enumerate(d['meta']['few']) if ok(k)]) & (d['S'] == s) & (d['F'] == 'familiar') & (d['c'] == 16)
            if q.any(): V.append([a(d, q, x) for x in ('many4+raw',) + S.CONV + ('told_x',)])
        V = np.array(V); b = 1 + int(np.argmax(V[:, 1:5].mean(0))); print(f'  {t:24s} best {S.CONV[b - 1]:12s} gain {st(V[:, 0] - V[:, b])}   headroom {np.mean(V[:, 5] - V[:, b]):+.2f}')
