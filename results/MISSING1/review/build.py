"""Review of MISSING1: cut the same objects as newworlds.py, keep objects, traits, outcomes. python build.py <folder for the cache>"""
import sys, os, pickle, numpy as np
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'); sys.path[:0] = [os.path.join(R, 'experiments', d) for d in ('MISSING1', 'OTHERKIND', 'SWITCH1')]
import newworlds as N
L = N.collect({e for v in N.NEW.values() for e in v[2]}); out = {}
for w, (F, TR, exts) in N.NEW.items():
    obj, kind, head = [], [], {}
    for e in exts:
        k, seen = [], set()
        for h, p in L.get(e, []):
            try:
                if not 200 <= os.path.getsize(p) < 3e6: continue
                raw = open(p, 'rb').read()
            except OSError: continue
            x = N.cut(w, raw, np.random.default_rng(int(h[:12], 16)))
            if x is not None and x not in seen: seen.add(x); k.append(x); b = np.frombuffer(raw, np.uint8); head.setdefault(e, []).append(((b > 127).mean(), (b == 0).mean()))
            if len(k) == N.EACH: break
        if len(k) >= N.LEAST: obj += k; kind += [e] * len(k)
    kind = np.array(kind); ref = np.zeros(len(kind), bool)
    for e in set(kind.tolist()): ref[np.flatnonzero(kind == e)[::2]] = True
    T = np.array([[bool(t(x)) for x in obj] for t in TR.values()]); ks = np.unique(kind)
    S = np.array([N.symbols(w, [x for x, q, e in zip(obj, ref, kind) if q and e == k]) for k in ks]); fs = list(F.values()); one = [[f(x) for x in obj] for f in fs]
    rows = one + [[g(y) for y in row] for row in one for g in fs]; parts = [(i, -1) for i in range(len(fs))] + [(i, j) for i in range(len(fs)) for j in range(len(fs))]; d = {}
    O = np.array([[d.setdefault((j, x), len(d)) for j, x in enumerate(row)] for row in rows], np.int32); use = ~ref; _, i = np.unique(O[:, use], axis=0, return_index=True)
    out[w] = dict(obj=obj, kind=kind, ref=ref, T=T, traits=list(TR), S=S, O=O[i], parts=np.array(parts)[i], funs=list(F)); print(w, {str(k): int((kind == k).sum()) for k in ks}, len(i))
    print('   bytes over 127 / zero bytes in whole files (mean share):', {e: tuple(np.round(np.mean(head[e], 0), 3).tolist()) for e in ks})
pickle.dump(out, open(os.path.join(sys.argv[1], 'm1.pkl'), 'wb'))
