"""X5 post hoc facts, part 2, after the advisor's check. The scorer's own picks; equal attempts; H3 per case."""
import json
from experiments import x5_run as X
R=[json.loads(l) for i in (0,1) for l in open(f'results/X5/main/run{i}.jsonl')]; F=[r for r in R if r['kind']=='fit']; g={}
for r in F: g.setdefault((r['rel'],r['table'],r['target'],r['body']),[]).append(r)
pick={k:max(sorted(v,key=lambda r:list(X.SLOT).index(r['comp'])),key=lambda r:(r['polished']['val'],r['val'],-r['start'])) for k,v in g.items()}
a=[r for k,r in pick.items() if k[0]=='back' and k[1] in X.RIGHT and r['polished']['val']>=.95]; u=[r['polished']['unmirrored'] for r in a]
print('scorer picks accepted',len(a),'min accuracy',min(u),'exact',sum(x==1 for x in u))
for rel in ('back','half'):
    v=[r for r in F if r['rel']==rel and r['table'] in ('sub','neg') and r['comp']==X.RIGHT[r['table']]]; print('right place, x-y and -(x+y):',rel,'accepted',sum(r['polished']['val']>=.95 for r in v),'of',len(v),'tries')
print('undo cases accepted with the right place only, three tries',{t:sum(any(r['polished']['val']>=.95 for r in v if r['comp']==X.RIGHT[t]) for k,v in g.items() if k[0]=='back' and k[1]==t) for t in X.RIGHT})
h=[v for k,v in g.items() if k[0]=='half']; print('half: cases with any free try >= .5:',sum(any(r['val']>=.5 for r in v) for v in h),'of',len(h),'| tries',sum(r['val']>=.5 for v in h for r in v),'of',sum(map(len,h)))
