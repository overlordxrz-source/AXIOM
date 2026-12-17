import json,sys,numpy as np
from collections import defaultdict
R=[json.loads(l) for l in open(sys.argv[1]+'/near.jsonl')]; g=defaultdict(list); print(len(R),'tries, seconds',sum(r['sec'] for r in R))
for r in R: g[r['name'],r['target'],r['body']].append(r)
for k,v in g.items(): b=max(v,key=lambda r:(r['pol'],r['val'],-r['start'])); print(k,'ACCEPT' if b['pol']>=.95 else 'reject','chosen val %.3f scored %.3f place %s'%(b['pol'],b['unm'],b['comp']),'agrees with unaltered law',round(b['agrees_unaltered'],4),'says unaltered on altered cells',b['on_altered_says_unaltered'],'tries',[(round(r['val'],2),round(r['pol'],3)) for r in v])
for s in (7701,7702): w=[max(r['pol'] for r in v)>=.95 for k,v in g.items() if k[:2]==('sub',s)]; print('fresh x-y',s,sum(w),'of',len(w),'tries',sum(r['pol']>=.95 for k,v in g.items() if k[:2]==('sub',s) for r in v))
N=48;I=np.arange(N); ok=n=0
for k,v in g.items():
    if k[0]!='sub': continue
    p=np.random.default_rng(k[1]*10+7).permutation(N)
    for r in v:
        if r['pol']>=.95: f=np.rint(np.array(r['U'])[p]*N).astype(int)%N; n+=1; ok+=len(set(f))==N and (f[(I[:,None]-I)%N]==(f[:,None]-f[None])%N).all()
print('strict correspondence in accepted fresh x-y',ok,'of',n,'| tries rescued from free validation <.5:',sum(r['pol']>=.95 and r['val']<.5 for r in R),'| polished values between .53 and .99:',sorted(round(r['pol'],3) for r in R if .53<r['pol']<.99))
