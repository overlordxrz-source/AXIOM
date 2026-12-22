import json, collections
R=[json.loads(l) for o in range(5) for l in open(f'results/X8/run/order{o}.jsonl')]
def ok(r):  # found and full audit
    a=r.get('audit','0/1'); n,d=map(int,a.split('/')) if '/' in str(a) else (0,1)
    return bool(r.get('found')) and n==d
print('audit field examples', collections.Counter(str(r.get('audit'))[:12] for r in R if r.get('found'))) 
for phase,cks in (('train',None),('held',(4,7))):
  for arms_name,excl in (('DSL arms only (excl S-train,S-full,R-feat,NN,L-flat,cache)',{'S-train','S-full','R-feat','NN','L-flat','cache'}),('excl textbook only',{'S-train','S-full'}),('all arms',set())):
    cell=collections.defaultdict(set); cellf=collections.defaultdict(set)
    for r in R:
      if r.get('phase')!=phase or r.get('arm') in excl or r.get('arm') is None: continue
      key=(r['order'],r.get('ck') if phase=='held' else 0,r['fam'])
      if ok(r): cell[key].add(r['arm'])
      if r.get('found'): cellf[key].add(r['arm'])
    solved=[k for k in cell if cell[k]]; alone=[(k,list(cell[k])[0]) for k in cell if len(cell[k])==1]
    print(phase,arms_name,'| cells solved (audited) by any arm:',len(solved),'| plain solved:',sum('plain' in cell[k] for k in solved),'| solved by exactly one arm:',len(alone), collections.Counter(a for _,a in alone), sorted(alone)[:8])
