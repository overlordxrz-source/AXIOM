import json,sys,numpy as np; from rev import *; import experiments.h2_ceiling as H
R=[json.loads(x) for x in open(sys.argv[1]+'/fresh.jsonl')]; E=[r for r in R if r['k'][:3] in('exp','nor')]
lose=lambda r:2*r['r']['broad-scale'][0]-r['r']['broad-scale'][1]<0
for g in('exp','nor'):
  for lo,hi in((0,1.5),(1.5,2),(2,9)):
    q=[r for r in E if r['k'][:3]==g and lo<max(r['law'])<=hi]; print(g,lo,hi,len(q),'broad loses clearly',sum(map(lose,q)),'median diff',np.median([r['r']['broad-scale'][0] for r in q]) if q else None, 'grid loses clearly',sum(2*r['r']['grid-scale'][0]-r['r']['grid-scale'][1]<0 for r in q))
big=sorted([r for r in E],key=lambda r:-max(r['law']))
for r in big[:2]+big[5:14:4]+[x for x in big if max(x['law'])<1.4][:1]:
    i=H.new_laws().__len__() and list(H.new_laws()).index(r['k']); d=generate(7702000+100*r['s']+i,r['law']); A=lambda mu:act(d['z'],d['beta'],mu); a=H.mixture(d,H.BROAD,(16,))[0]; b=broad(d,(16,))[16]
    print(r['k'],r['s'],'max %.2f'%max(r['law']),'mine vs repo broad max diff %.1e'%abs(a-b).max(),'broad-scale repo %.3f mine %.3f stored %.3f'%((A(a)-A(scale(d,16))).mean(),(A(b)-A(scale(d,16))).mean(),r['r']['broad-scale'][0]))
