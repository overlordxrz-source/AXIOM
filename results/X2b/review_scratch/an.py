import json,itertools,sys,numpy as np
R=[json.loads(l) for l in open(sys.argv[1]+'/train.jsonl')]
P=[r for r in R if r['job']=='P2']
print('mean final',np.mean([r['final']['held'] for r in P]),'single recorded',np.mean([r['recorded'] for r in P]),'steps',np.mean([r['steps'] for r in P]),[(r['seed'],r['table'],round(r['final']['held'],3),r['steps']) for r in P])
V=np.array([r['trial_val'] for r in P]);H=np.array([r['trial_held'] for r in P])
print('share of inits >=.9 held by 500 steps',(H>=.9).mean(1).round(2),'init sd',[V[i:i+3].std(1,ddof=1).mean().round(3) for i in(0,3,6)], 'body mean',[H[i:i+3].mean().round(3) for i in(0,3,6)],'overall',(H>=.9).mean())
for k in(1,2,3,5,9):
    a=[];m=[]
    for c in itertools.combinations(range(9),k):
        c=list(c);j=V[:,c].argmax(1);h=H[np.arange(9),np.array(c)[j]];a.append((h>=.9).sum());m.append(h.mean())
    print(k,'restarts, NOT finished: mean cells>=.9 %.2f of 9, P(>=8) %.2f, mean held %.3f'%(np.mean(a),np.mean(np.array(a)>=8),np.mean(m)))
