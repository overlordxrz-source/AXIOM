"""Reviewer: cuts the same objects as worlds.py (half 1), keeps raw objects, kinds, answers. Cache goes to the folder given as argument."""
import sys, os, pickle, numpy as np, time
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); sys.path[:0] = [os.path.join(R, 'experiments', 'OTHERKIND'), os.path.join(R, 'experiments', 'SWITCH1')]
import worlds as V
t = time.time(); L = V.collect(int(sys.argv[2]) if len(sys.argv) > 2 else 1); print('files per type', {k: len(v) for k, v in L.items()}, f'{time.time()-t:.0f} s')
out = {}
for w in ('lines', 'bytes', 'tables', 'orders'):
    obj, kind, src = [], [], []
    for e in V.TEXT if w == 'lines' else V.BYTES:
        k, seen, s = [], set(), []
        for h, p in L.get(e, []):
            try:
                if not 200 <= os.path.getsize(p) < 3e6: continue
                raw = open(p, 'rb').read()
            except OSError: continue
            x = V.cut(w, raw, np.random.default_rng(int(h[:12], 16)))
            if x is not None and x not in seen: seen.add(x); k.append(x); s.append(p)
            if len(k) == V.EACH: break
        if len(k) >= 85: obj += k; kind += [e] * len(k); src += s
    rows, names = V.answers(w, obj); out[w] = dict(obj=obj, kind=np.array(kind), src=src, names=names, code=V.code(rows)); print(w, len(obj), len(rows), len(np.unique(out[w]['code'], axis=0)), f'{time.time()-t:.0f} s', flush=True)
pickle.dump(out, open(os.path.join(sys.argv[1], 'cache%s.pkl' % (sys.argv[2] if len(sys.argv) > 2 else '')), 'wb'))
