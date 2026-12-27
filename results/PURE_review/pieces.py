"""look-up control rescored from the texts; and near misses / wrong look-ups in the counted accounts"""
import json,re
from solve import parse,R
g=n=e=0
for f in ('pieces_1.json','pieces_2.json'):
    o=json.load(open(R+'PURE1/'+f))['result']
    for q in o:
        P=parse(R+'PURE1/texts/'+q['id']+'.txt');s=t=P['start']
        for c,z in zip(q['seq'],q['r']['shown']):
            z=tuple(map(int,re.findall(r'\d+',z)[:2]));t=P['T'][c][t];n+=1;g+=(P['T'][c][s]==z);s=z
        e+=(s==t); print(q['id'],q['seq'],'leads to goal',s==P['goal'],'end right',s==t)
print('look-ups right',g,'of',n,'ends',e)
K={(d,x['arm'],x['world']):x['id'] for d in ('PURE1','PURE2') for x in json.load(open(R+d+'/key.json'))}
P=parse(R+'PURE1/texts/'+K[('PURE1','farplacebo',0)]+'.txt')
print('world 0: images of the places a=b',{c:[P['T'][c][(a,a)] for a in range(5)] for c in 'ABCD'})
P=parse(R+'PURE1/texts/'+K[('PURE1','nothing',3)]+'.txt'); print('w3 predecessors of',P['goal'],{c:[s for s,u in P['T'][c].items() if u==P['goal']] for c in 'ABCD'})
P=parse(R+'PURE1/texts/'+K[('PURE1','nothing',1)]+'.txt'); print('w1 predecessors of',P['goal'],{c:[s for s,u in P['T'][c].items() if u==P['goal']] for c in 'ABCD'})
