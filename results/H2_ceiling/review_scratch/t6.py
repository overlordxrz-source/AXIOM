import json,sys,numpy as np,collections
R=[json.loads(x) for x in open(sys.argv[1]+'/fresh.jsonl')]; w=lambda x,t=.01:x[0]>=t and x[1]>0
for p in R[0]['r'].keys()|R[12]['r'].keys():
    by=collections.defaultdict(list); 
    for r in R:
        if p in r['r']: by[r['k'][:3]].append(r['r'][p])
    main=[sum(w(r['r'][p]) for r in R if r['s']==s and r['k'][:3]!='spa' and p in r['r']) for s in range(20)]; print(f'{p:14s}',{g:(f"{sum(map(w,v))}/{len(v)}",round(np.mean([x[0] for x in v]),3)) for g,v in by.items()},'main-12 counts',sorted(main),'>=9:',sum(m>=9 for m in main))
print('C9 per seed',sorted(sum(w(r['r']['broad-scale']) for r in R if r['s']==s and r['k'][:3]=='spa') for s in range(20)))
for t in (0,.01,.02): print('thr',t,'C7>=9 seeds',sum(sum(w(r['r']['broad-scale'],t) for r in R if r['s']==s and r['k'][:3]!='spa')>=9 for s in range(20)))
for nm,c in (('max<=1.5',lambda m:m<=1.5),('1.5<max<=2',lambda m:1.5<m<=2),('max>2',lambda m:m>2)):
    q=[r for r in R if r['k'][:3]=='exp' and c(max(r['law']))]; print('exp',nm,len(q),{p:(f"{sum(w(r['r'][p]) for r in q if p in r['r'])}/{sum(p in r['r'] for r in q)}",round(np.mean([r['r'][p][0] for r in q if p in r['r']]),3)) for p in('broad-scale','wide-scale','wide-broad','three-scale','three-broad','grid-scale','grid-broad')})
print('told min',min(r['r']['told-fixed'][0] for r in R)); print('scale beats broad clearly',collections.Counter(r['k'][:3] for r in R if 2*r['r']['broad-scale'][0]-r['r']['broad-scale'][1]<0))
