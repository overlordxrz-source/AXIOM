"""POST HOC: known-surface gain at 16 answers with the 8 kinds weighted equally (12 seeds; best conventional arm chosen per kind by its mean)."""
import sys, collections, numpy as np; sys.path.insert(0, 'experiments/x10'); import score_x10 as S
R = S.load(sys.argv[1:]); n = R[0]['names']
for C in (S.CONV, ('raw', 'kernel_wide', 'pca_expert')):
    for s in ('familiar', 'unfamiliar'):
        D = collections.defaultdict(list)
        for d in R:
            for h, k in enumerate(d['meta']['few']): q = (d['S'] == s) & (d['F'] == 'familiar') & (d['c'] == 16) & (d['j'] // 4 == h); D[k].append([100 * d['ok'][q][:, n.index(x)].mean() for x in ('many4+raw',) + C])
        g = {k: round(float(np.mean(np.array(v)[:, 0]) - np.array(v)[:, 1:].mean(0).max()), 2) for k, v in D.items()}; print(C, s, 'equal weight', round(float(np.mean(list(g.values()))), 2), g)
