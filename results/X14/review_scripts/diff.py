import json,sys,numpy as np
for f in('B_3','A_asym_2','A_new_2'):
    a,b=(json.load(open(f'{d}/{f}.json'))['rec'] for d in(sys.argv[1]+'/out','results/X14')); ks=[(i,m,q) for i,r in enumerate(a) for m in r['r'] for q in r['r'][m]]
    d=np.array([abs(a[i]['r'][m][q]-b[i]['r'][m][q]) for i,m,q in ks]); print(f,len(ks),'values; differing',(d>0).sum(),'max',d.max(), 'meta same',all({k:v for k,v in x.items() if k!='r'}=={k:v for k,v in y.items() if k!='r'} for x,y in zip(a,b)), {m:int(sum(1 for (i,mm,q),e in zip(ks,d) if mm==m and e>0)) for m in a[0]['r'] if any(e>0 for (i,mm,q),e in zip(ks,d) if mm==m)})
