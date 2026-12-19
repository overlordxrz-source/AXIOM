import json,sys,collections
D=collections.defaultdict(list); T=collections.defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f):
        r=json.loads(l)
        if r['kind']=='acq': print(r); continue
        for a,v in r['res'].items(): D[r['kind'],a,r['c']].append(v)
        for a,v in r['t'].items(): T[a].append(v)
for kd in ('grammar','johnson','weitzman','rework'):
    print(kd,'(labels 2 4 8 16 32 64)')
    for a in dict.fromkeys(k[1] for k in D):
        if (kd,a,64) in D: print(f'  {a:11s}',' '.join(f'{100*sum(D[kd,a,c])/len(D[kd,a,c]):5.1f}' for c in (2,4,8,16,32,64)))
print('seconds per problem',{a:round(sum(v)/len(v),4) for a,v in T.items()})
