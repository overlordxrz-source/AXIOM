"""Told 5 (exploratory): what does the proof itself cost once the right automaton is known, for five-state machines? The whole room between that and the best search without memory. No learner."""
import sys, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N
z = np.load(sys.argv[1]); H, need, d, r, c = z['m'], z['need'], z['d'], z['res'], z['cost']; rng = np.random.default_rng(0)
for q in range(1, 8):
    I = np.where(need == q)[0]; I = I[rng.permutation(len(I))[:1500]]; t = []
    for i in I: a = d[i][:2 * q]; a = np.where(a < 0, 0, a).astype(np.uint8); m = N.mirror(H[i]) if r[i, 1] else np.ascontiguousarray(H[i], np.int8); ok, mv = N.closure(m, a); assert ok == 1; t.append(mv)
    t = np.array(t); print(f'needs {q}: {len(I)} machines; told: mean {t.mean():.0f}, median {np.median(t):.0f} moves; search without memory: mean {c[I, 0].mean():.0f}, median {np.median(c[I, 0]):.0f}; told/search in the means {t.mean() / c[I, 0].mean():.4f}')
