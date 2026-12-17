"""Is x+y handicapped by this pipeline, or was target 9401 hard? Exploratory; no X5 seed is used."""
import json, torch, numpy as np
from experiments import x4b_run as B, x2_groups as G, x5_pilot as P, x5_run as R
torch.set_num_threads(1); L=[json.loads(l) for l in open('results/X4b/main/run.jsonl')]
m=G.Net(48); m.load_state_dict(torch.load('results/X4b/main/body_sum_5100.pt')); [p.requires_grad_(False) for p in m.parameters()]
for j in range(2):
    a,_=B.align(P.Composed(m,None,()),B.table('add',5401),5401,j); o=[r for r in L if r['kind']=='fit' and (r['body'],r['table'],r['target'],r['start'])==(5100,'add',5401,j)][0]; print('5100 start',j,'equals X4b log',a['curve']==o['curve'] and a['unmirrored']==o['unmirrored'],a['unmirrored'])
for body in (9105,9106):
    q,m,_,_=R.make(body); M=P.Composed(m,None,())
    for s in (5401,5402,9402):
        T=B.table('add',s); r=[]
        for j in range(3): a,E=B.align(M,T,s,j); b,_=R.snap(M,q,T,s,E); r.append((round(a['val'],2),round(a['unmirrored'],2),round(b['polished']['unmirrored'],2)))
        print(body,s,r,flush=True)
