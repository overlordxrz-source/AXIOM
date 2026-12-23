"""Did the 200-class room of k0.py limit it? For the machines it does not prove: how often was the description too large (react returns 0) and how often was it built but refused by the checker."""
import sys, collections, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, k0 as K
z, o = np.load('scratch/never/left7.npz'), np.load('scratch/never/k0_left.npz')['o']; F = np.where(o[:, 0] < 0)[0]; per = collections.Counter(); any_, all2 = 0, 0; big = []
for i in F:
    r = []
    for k, L in K.STEPS:
        for t in (np.ascontiguousarray(z['m'][i], np.int8), N.mirror(z['m'][i])): d, _ = K.build(t, k, L); r.append(len(d) == 0); per[(k, L, 'too large' if r[-1] else 'refused')] += 1
    any_ += any(r); all2 += all(r[-4:])
print('not proved:', len(F), '| at least one try too large:', any_, '| every try at depth 4 too large:', all2); [print(k, v) for k, v in sorted(per.items())]
c = o[o[:, 0] >= 0, 2]; print('classes used where proved: over 100:', int((c > 100).sum()), 'over 150:', int((c > 150).sum()), 'of', len(c))
