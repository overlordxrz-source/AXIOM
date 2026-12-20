import json,numpy as np
L={w:[json.load(open(f'results/X14/A_{w}_{s}.json'))['rec'] for s in range(6)] for w in('asym','sym','new')}
for n in L['sym'][0][0]['r']:
    if n=='oracle': continue
    t=np.array([r['r'][n]['twin']-50 for w in L for R in L[w] for r in R]); c=np.array([r['r'][n]['acc']-r['r'][n]['cen'] for R in L['sym'] for r in R]); print(n,*(f'{v.mean():+.2f} z{v.mean()/v.std(ddof=1)*len(v)**.5:+.1f}' for v in(t,c)),end=' | ')
