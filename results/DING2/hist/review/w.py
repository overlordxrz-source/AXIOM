from hist_copy import *
from collections import Counter
c={}
for mu in (1,11):
    r=[practise(s,mu) for s in range(301,331)]; k=pow(mu,-1,P); c[mu]=Counter(min(z['wave']*mu%P,P-z['wave']*mu%P) for z in r)
    print('steps of',mu,'30 fresh starts: strongest wave in units of the practised step',sorted(c[mu].items()),'raw',sorted(Counter(z['wave'] for z in r).items()),'updates median',sorted(z['t'] for z in r)[15],'cap',sum(z['t']==5000 for z in r),flush=True)
