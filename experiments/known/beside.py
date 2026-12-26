"""KNOWN1, the two side counts (no vote). python3 -B beside.py KEYDIR LISTDIR FIRST.json SECOND.json      Written before any merge was read.
narrower count: builds with a counting entry whose collector had no doubt who states the link; second merger: same score, and how far the two groupings agree"""
import json,sys,itertools
from known1 import score,counts
K,D,A,B=sys.argv[1:5]; key=json.load(open(K+'/mix_key.json')); back=json.load(open(K+'/second_to_first.json'))
src={(k,str(e['n'])):e['stated_by'].lower() for k in '123' for e in json.load(open(f'{D}/{k}/links.json'))}
sure={i for i,v in key.items() if v['who']!='planted' and not any(w in src[v['who'],v['src']] for w in('not sure','no statement','not recalled'))}
M1={m['id']:m for m in json.load(open(A))}; M2={back[m['id']]:dict(m,id=back[m['id']]) for m in json.load(open(B))}
for n,M in(('FIRST (decides)',M1),('SECOND (check)',M2)):
    print('==',n); score(M,key)
    for t,ok in(('strict',lambda m:m['needs_time']==0),('wide',lambda m:True)): print(f'  narrower count, {t}: builds with a link whose source the collector was sure of',len({m['label'] for i,m in M.items() if i in sure and counts(m) and ok(m)}))
I=[i for i in M1 if key[i]['who']!='planted']; a=b=c=0
for x,y in itertools.combinations(I,2):
    p=M1[x]['label']==M1[y]['label']; q=M2[x]['label']==M2[y]['label']; a+=p and q; b+=p and not q; c+=q and not p
print('== pairs joined by both',a,'| only by the first',b,'| only by the second',c,'| shared part of all joined pairs %.2f'%(a/max(1,a+b+c)))
for f in('own','exact','needs_time','reserved'): print('  mark',f,'same in',sum(M1[i][f]==M2[i][f] for i in I),'of',len(I))
both=[i for i in I if counts(M1[i]) and counts(M2[i]) and M1[i]['needs_time']==M2[i]['needs_time']==0]
# smallest reading: an entry counts only if both let it count; two entries are one build if either merger joins them
par={i:i for i in both}
def r(i):
    while par[i]!=i: i=par[i]
    return i
for M in(M1,M2):
    first={}
    for i in both: l=M[i]['label']; par[r(i)]=r(first.setdefault(l,i))
print('== smallest reading (both must let an entry count, either may join), strict:',len({r(i) for i in both}),'builds from',len(both),'entries')
