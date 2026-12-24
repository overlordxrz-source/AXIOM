# how often is a later kind really a new combination of an exit number and a goal both already met? (random order, exact by 200000 orders)
import numpy as np; g=np.random.default_rng(1); K=[(1,'s')]+[(d,x) for d in (2,3,4) for x in 'smn']; c=np.zeros((10,3))
for _ in range(100000):
    o=g.permutation(10); D,G=set(),set()
    for t,k in enumerate(o):
        d,x=K[k]; c[t]+=[d in D and x in G,(d in D)!=(x in G),d not in D and x not in G]; D.add(d); G.add(x)
print('position: both seen / one seen / none'); [print(t+1,(v/1e5).round(2)) for t,v in enumerate(c)]
