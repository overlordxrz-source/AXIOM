"""Paired differences phi7 - other arm (points), per seed, mean over the 3 non-copies and on Johnson. Post hoc."""
import json, sys, numpy as np
R=[json.loads(l) for l in open(sys.argv[1])]; A={(r['seed'],r['fam'],r['c'],a):v[0] for r in R if r['kind']=='held' for a,v in r['res'].items()}
S=sorted({k[0] for k in A}); ref=sys.argv[2] if len(sys.argv)>2 else 'phi7'; arms=[a for a in dict.fromkeys(k[3] for k in A) if a!=ref]
for c in (4,16,64,256):
    print(f'-- {c} labels: {ref} minus arm, mean +- t95 half width (seeds in favour)')
    for a in arms:
        o=[]
        for F in (['johnson'],['johnson','weitzman','rework']):
            d=np.array([100*np.mean([A[s,f,c,ref]-A[s,f,c,a] for f in F]) for s in S]); o.append(f'{d.mean():+6.1f} +- {2.365*d.std(ddof=1)/len(d)**.5:4.1f} ({(d>0).sum()}/{len(d)})')
        print(f'   {a:14s} Johnson {o[0]}   non-copies {o[1]}')
