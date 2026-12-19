import json, glob, numpy as np, sys; sys.path.insert(0, 'experiments/x11'); from x11 import CONV; K = json.load(open('results/X11/similar.json'))['kinds']; R = {}
for f in glob.glob('results/X11/gate_*.json'):
    d = json.load(open(f)); n = d['names']
    for k, v in d['out'].items(): R.setdefault(k, {}).setdefault('spec' if d['what'] != 'all16' else 'all16', []).append(np.array(v)[:, :, 1].mean((0, 1)))
print('16 answers; gain of description + raw over the best conventional arm, mean of seeds 90, 91 [each]; best conventional chosen per kind on the seed mean')
for k in K:
    o = []
    for w in ('spec', 'all16'):
        v = R[k].get(w); 
        if v is None: continue
        m = np.mean(v, 0); b = max(CONV, key=lambda a: m[n.index(a)]); g = [x[n.index('net+raw')] - x[n.index(b)] for x in v]; o.append(f'{w}: {np.mean(g):+5.1f} {np.round(g, 1)} alone {np.mean([x[n.index("net")] - x[n.index(b)] for x in v]):+5.1f}')
    print(f'{k:18s} best {b:12s}{m[n.index(b)]:5.1f} told_x {m[n.index("told_x")] - m[n.index(b)]:+5.1f} | ' + ' | '.join(o))
