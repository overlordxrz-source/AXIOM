"""X5 post hoc facts, written AFTER the score was read. Not registered."""
import json, numpy as np
from collections import Counter, defaultdict
D='results/X5/main'; R=[json.loads(l) for i in (0,1) for l in open(f'{D}/run{i}.jsonl')]; Z={k:v for i in (0,1) for k,v in np.load(f'{D}/symbols{i}.npz').items()}
F=[r for r in R if r['kind']=='fit']; C=[r for r in R if r['kind']=='control']; OK=dict(add='none',sub='y',neg='z'); N=48; I=np.arange(N)
key=lambda r:f"{r['body']}_{r['table']}_{r['target']}_{r['rel']}_{r['comp']}_{r['start']}"
def place(r):
    """Is U(symbol p[i]) = k*i/48 for one k coprime to 48 (the exact correspondence)? returns k and worst error in wheel steps (1/48 turn), best over k and no shift"""
    p=np.random.default_rng(r['target']*10+['add','neg','sub','isotope'].index(r['table'])).permutation(N); u=Z[key(r)+'_U'][p]*N; best=None
    for k in range(1,N):
        if np.gcd(k,N)>1: continue
        for c in range(N):                                   # the laws allow only c with c=c+c (add: 0), reported to see whether that is what was found
            e=np.abs((u-k*I-c+N/2)%N-N/2).max()
            if best is None or e<best[2]: best=(k,c,float(e))
    return best
acc=[r for r in F if r['rel']=='back' and OK.get(r['table'])==r['comp'] and r['polished']['val']>=.95]; pl=[(r,place(r)) for r in acc]
print('accepted tries at right slot',len(acc),'| placement error under half a step',sum(p[2]<.5 for _,p in pl),'| worst error',round(max(p[2] for _,p in pl),3),'| shifts found by table',{t:dict(Counter(p[1] for r,p in pl if r['table']==t)) for t in OK},'| k values',dict(Counter(p[0] for _,p in pl)))
rej=[r for r in F if r['rel']=='back' and OK.get(r['table'])==r['comp'] and r['polished']['val']<.95]; print('rejected tries at right slot',len(rej),'placement error under half a step',sum(place(r)[2]<.5 for r in rej))
print('any accepted at a wrong slot',sum(r['polished']['val']>=.95 for r in F if r not in acc))
g=defaultdict(list)
for r in F: g[r['rel'],r['table'],r['body'],r['target']].append(r)
print('true cases not accepted',[(k[1:],round(max(r['polished']['val'] for r in v),3)) for k,v in g.items() if k[0]=='back' and k[1] in OK and max(r['polished']['val'] for r in v)<.95])
print('highest polished validation below the bar, any try of any kind',sorted([round(r['polished']['val'],3) for r in F+C if r['polished']['val']<.95])[-5:],'| lowest accepted',min(r['polished']['val'] for r in acc))
print('lowest accuracy on scored entries among chosen accepted',min(max(v,key=lambda r:r['polished']['val'])['polished']['unmirrored'] for k,v in g.items() if max(r['polished']['val'] for r in v)>=.95))
S=lambda f:round(float(np.mean([f(r) for r in acc])),3); print('accepted tries: free',S(lambda r:r['unmirrored']),'snapped, no polish',S(lambda r:r['snapped']['unmirrored']),'polished',S(lambda r:r['polished']['unmirrored']),'| snapped validation already >= .95 in',sum(r['snapped']['val']>=.95 for r in acc),'| free validation already >= .95 in',sum(r['val']>=.95 for r in acc),'of',len(acc))
for t in ('D24','Z2xZ24','isotope'): print(t,'best free validation',round(max(r['val'] for r in F if r['table']==t),3),'best polished',round(max(r['polished']['val'] for r in F if r['table']==t),3))
h=[r for r in F if r['rel']=='half']; print('half: free validation >= .5 in',sum(r['val']>=.5 for r in h),'of',len(h),'by body',dict(Counter(r['body'] for r in h if r['val']>=.5)),'best free',round(max(r['val'] for r in h),3))
for t in ('sub','neg'):                                       # shared relabelings: does one target carry it?
    print(t,{s:(sum(max(r['polished']['val'] for r in v)>=.95 for k,v in g.items() if k[0]=='back' and k[1]==t and k[3]==s)) for s in (5601,5602)},'of 8 per target; start-level by body',{b:sum(r['polished']['val']>=.95 for r in F if r['rel']=='back' and r['table']==t and r['comp']==OK[t] and r['body']==b) for b in range(5500,5508)},'of 6')
B=[r for r in R if r['kind']=='body']; ro=[r for r in B if r['source']=='rotor']
print('COSTS source steps, eight bodies',sum(r['ran'] for r in ro),'+ controls',sum(r['ran'] for r in B)-sum(r['ran'] for r in ro),'| relation steps',sum(2*r['relation_steps'] for r in B),'| search steps',sum(r['ran'] for r in F),'+ controls',sum(r['ran'] for r in C),'| polish steps',500*len(F),'+ controls',500*len(C),'| seconds',[r['t'] for r in R if r['kind']=='end'])
print('per true case: search',np.mean([sum(r['ran'] for r in v) for k,v in g.items() if k[0]=='back' and k[1] in OK]),'polish 4500 | per accepted true case, all tries on all 48',round(sum(r['ran']+500 for k,v in g.items() if k[0]=='back' and k[1] in OK for r in v)/42))
