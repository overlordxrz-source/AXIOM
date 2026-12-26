"""MATCH1 addendum: the reader sees names only.  python3 -B match1_names.py"""
import json,re
from match1 import O,Q,rows,clean,test,TOP
F={k:set(v) for k,v in json.load(open(O+'found.json')).items()}; d=json.load(open(O+'plan.json')); own={}; odd=0; wrong=0
for q in Q: own.setdefault(q['card'],set()).add(q['q'])
law={c:own[c]|(own['007']|own['181'] if c in('007','181') else set()) for c in own}; N=set()
for x in json.load(open(O+'picks_names.json')):
    g=d['groups'][int(x['id'].split('_')[1])-1]; D=rows(x['text'])
    for j,q in enumerate(g['A']):
        z=[y for y in dict.fromkeys(map(int,re.findall(r'\d+',D.get(j+1,'')))) if 1<=y<=len(g['B'])][:TOP]; odd+=len(z)<TOP; P={g['B'][y-1] for y in z}
        if P&(law[Q[q]['card']]-{q}): N.add(q)
        wrong+=bool(P&(law[Q[(q+37)%206]['card']]-{q}))
C=clean(); K={q['q'] for q in Q if q['card'] in C}; E={q for f in json.load(open(O+'alike_names.json'))['first'] for q in(f,f+1)}; assert E<=K and len(E)==44
print('lines with fewer than five numbers',odd,'| partner of another question found',wrong)
for n,S in(('79 links, decides',K),('57 links, names not alike',K-E),('22 links, names alike',E),('all 103',set(range(206)))):
    print(f'{n:26s} sides {len(S):3d} | reader: names {len(N&S)}, plain {len(F["reader plain"]&S)}, bare {len(F["reader bare"]&S)}',end='')
    for a in('reader bare','reader plain'): u,w=test(F[a]&S,N&S),test(N&S,F[a]&S); print(f' | {a[7:]} against names {u[0]} to {u[1]}, p {u[2]:.4f}, other way {w[2]:.4f}',end='')
    print()
json.dump(sorted(N),open(O+'found_names.json','w'))
