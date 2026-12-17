import json,itertools,math,numpy as np
from collections import defaultdict
P='results/X4b/main/run.jsonl'; L=[json.loads(l) for l in open(P)]; V={(r['law'],r['i'],r['table'],r['target'],r['start']):r for r in L if r['kind']=='fit'}; OWN=dict(add='sum',neg='neg',sub='diff'); LW=list(OWN.values()); TS=(5401,5402)
e=lambda k,c=500:max(v for s,v in V[k]['curve'] if s<=c); C=[(t,s,i) for t in OWN for s in TS for i in range(8)]; nine=lambda t,s,i:[(l,i,t,s,j) for l in LW for j in range(3)]
ch=[max(nine(*c),key=e) for c in C]; print('right',sum(k[0]==OWN[k[2]] for k in ch),'ties at top',sum(sum(e(k)==e(w) for k in nine(*c))>1 for c,w in zip(C,ch)),'final val<.9',sum(V[k]['val']<.9 for k in ch))
print('steps',np.mean([sum(min(V[k]['ran'],500) for k in nine(*c))+max(0,V[w]['ran']-500) for c,w in zip(C,ch)]),'all nine to end',np.mean([sum(V[k]['ran'] for k in nine(*c)) for c in C]))
fu=[max(nine(*c),key=lambda k:V[k]['val']) for c in C]; print('full-run choice',np.mean([V[k]['unmirrored'] for k in fu]),sum(k[0]==OWN[k[2]] for k in fu))
for c in (500,250): print('one start, cap',c,sum(max(((l,i,t,s,j) for l in LW),key=lambda k:e(k,c))[0]==OWN[t] for t,s,i in C for j in range(3)),'three starts',sum(max(nine(*q),key=lambda k:e(k,c))[0]==OWN[q[0]] for q in C))
m=[max(e((OWN[t],q[LW.index(OWN[t])],t,s,j)) for j in range(3))-max(e((l,q[n],t,s,j)) for n,l in enumerate(LW) if l!=OWN[t] for j in range(3)) for t in OWN for s in TS for q in itertools.product(range(8),repeat=3)]; print('512 combos',len(m),'wrong',sum(x<=0 for x in m),'min lead',min(m))
w=[r for r in V.values() if r['table'] in OWN and OWN[r['table']]==r['law'] and r['law']!='diff']; q=[r for r in w if r['share']>=.5 and math.gcd(r['freq'],48)==1]; print('Q7',len(q),sum(r['unmirrored']>=.9 for r in q),'other >=.9',sum(r['unmirrored']>=.9 for r in w if r not in q),'max sub own',max(r['unmirrored'] for r in V.values() if r['table']=='sub'),'wrong max',max(r['unmirrored'] for r in V.values() if r['table'] in OWN and OWN[r['table']]!=r['law']))
A=[json.loads(l) for l in open('results/X4a/main/run.jsonl')]; g=defaultdict(list)
for r in A:
    if r['kind']=='fit': g[r['arm'],r['table']].append((max(v for s,v in r['curve'] if s<=500),r['val']))
print('X4a early/final val max'); [print(k,np.round(np.max(v,0),3),len(v)) for k,v in g.items() if k[1]!='Z48' and k[0] in('rotor','Z48','mid')]
print('X4a rotor Z48 single mean',np.mean([r['unmirrored'] for r in A if r['kind']=='fit' and r['arm']=='rotor' and r['table']=='Z48']))
