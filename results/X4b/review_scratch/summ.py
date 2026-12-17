import json,sys,numpy as np
from collections import defaultdict
D=sys.argv[1]
for fn,key in (('untied',('body','table')),('more',('body','table')),('fresh',('law','table'))):
    R=[json.loads(l) for l in open(f'{D}/{fn}.jsonl')]; print('==',fn,'fits',sum('un' in r for r in R),'end',R[-1])
    c=defaultdict(list); a=defaultdict(list)
    for r in R:
        if 'un' in r: c[r[key[0]],r[key[1]],r['seed'],r.get('target',5401)].append(r); a[r[key[0]],r[key[1]]].append(r)
        elif 'competence' in r: print(r)
    for k in a:
        ch=[max(v,key=lambda r:(r['val'],-r['start'])) for q,v in c.items() if q[:2]==k]
        print(k,'chosen mean %.3f'%np.mean([r['un'] for r in ch]),'held %.3f'%np.mean([r['held'] for r in ch]),'chosen',[round(r['un'],3) for r in ch],'all',[round(r['un'],3) for r in a[k]],'fit',[round(r['fit'],2) for r in a[k]],'known-fit')
    if fn=='fresh':
        ev=lambda r:max(v for s,v,_ in r['curve'] if s<=500)
        for t in ('add','neg','sub'):
            for s in (5411,5412): w=max((r for r in R if r.get('table')==t and r.get('target')==s),key=ev); print('short-trial choice',t,s,w['law'],round(w['un'],3),'early',{l:max(ev(r) for r in R if r.get('table')==t and r.get('target')==s and r['law']==l) for l in('sum','neg','diff')})
