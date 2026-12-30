"""Are 'pairs' and 'bits' separate material? Same files, same places? Also: functions already used in OTHERKIND. python overlap.py <cache folder>"""
import sys, os, numpy as np
from own import D
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'); sys.path[:0] = [os.path.join(R, 'experiments', d) for d in ('MISSING1', 'OTHERKIND', 'SWITCH1')]
import newworlds as N, worlds as Q
raw = lambda w, x: b''.join(int(v).to_bytes(2, 'little') for v in x) if w == 'pairs' else bytes(int(''.join(map(str, x[a:a + 8])), 2) for a in range(0, 48, 8))
P, B = D['pairs'], D['bits']; tot = n = 0; r = np.random.default_rng(1)
for k in np.unique(B['kind']):
    p = [raw('pairs', x) for x, e in zip(P['obj'], P['kind']) if e == k]; b = [raw('bits', x) for x, e in zip(B['obj'], B['kind']) if e == k]; hit = sum(any(x in y for y in p) for x in b); tot += hit; n += len(b); print(k, f'{hit}/{len(b)}', end='; ')
print(f'\nbits objects lying inside a pairs object of the same type: {tot}/{n} = {tot / n:.0%}')
print('OTHERKIND lines:', list(Q.LINES)); print('OTHERKIND lists:', list(Q.LISTS)); print('same names in the new worlds:', {w: sorted(set(v[0]) & (set(Q.LINES) | set(Q.LISTS))) for w, v in N.NEW.items()}); print('types in OTHERKIND', Q.TEXT, Q.BYTES)
