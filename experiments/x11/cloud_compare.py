"""Addendum 2, check before launch: the five practice specialists (seed 90, never counted) on Modal against the Mac's committed files."""
import json, numpy as np
ROOM = json.load(open('experiments/x11/room.json')); P = {json.loads(l)['name']: json.loads(l) for l in open('results/X11/cloud_check/provenance.jsonl')}; D, C, W = [], [], []
for k in ROOM:
    f = f'gate_{k}_90.json'; a, b = (json.load(open(f'results/X11/{d}{f}')) for d in ('', 'cloud_check/')); assert a['names'] == b['names']; x, y = np.array(a['out'][k], float), np.array(b['out'][k], float); assert x.shape == y.shape; j = a['names'].index
    c = max(np.abs(x[..., j(m)] - y[..., j(m)]).mean() for m in ('raw', 'kernel', 'kernel_wide', 'pca_expert', 'told_x')); d = (y - x)[:, :, 1, j('net+raw')].mean(); C.append(c); D.append(d); W.append(P[f]['wall'])
    print(f'{k:18s} conventional arms differ by {c:.4f}; net+raw Modal - Mac {d:+.2f}; train acc {a["train_acc"]:.3f} / {b["train_acc"]:.3f}; {b["sec"]:.0f} s training, {W[-1]} s in all; {P[f]["cpu"]}')
proj = max(W) * 2 / 60; ok = [max(C) <= .1, abs(np.mean(D)) <= 2 and max(map(abs, D)) <= 4, proj <= 60]
print(f'1 conventional {max(C):.4f} <= 0.1: {ok[0]}\n2 net+raw mean {np.mean(D):+.2f} within 2, largest {max(map(abs, D)):.2f} within 4: {ok[1]}\n3 projected full run {proj:.0f} min <= 60: {ok[2]}\nPASSED: {all(ok)}')
