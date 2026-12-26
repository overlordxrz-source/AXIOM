"""After RECALL1: do the rules hand over the other side's words?  python3 -B leak.py   (exploratory)"""
import json,re,collections,sys
O='results/RECALL1/'; I={i['item']:i for i in json.load(open(O+'items_key.json'))}; V=collections.defaultdict(list)
for g in(1,2):
    for v in json.load(open(f'{O}grader_{g}/grades.json')): V[v['item']].append(v['any'])
Q=[q for q in json.load(open(O+'questions.json')) if q['kind']=='link']; C={x['card']:x for b in range(1,12) for x in json.load(open(f'results/KNOWN1/cards2/batch_{b}.json'))}
hit={(I[i]['card'],I[i]['arm']):min(V[i])==2 for i in I if I[i]['kind']=='link'}
STOP=set('the of a an and or in on at by to from with is are as for per its it that one each all not no be into under over than when which their number rate total amount'.split())
W=lambda s:{w[:5] for w in re.findall(r'[a-z]+',s.lower()) if len(w)>2 and w not in STOP}
R=[]
for q in Q:
    if q['arm']!='rule': continue
    c=C[q['card']]; a=q['shown']==c['side_a']; P=[p.split('=') for p in c['pairs']]; own=W(q['shown']+' '+' '.join(p[0 if a else 1] for p in P)); far=W(q['target']+' '+' '.join(p[1 if a else 0] for p in P)); leak=(W(c['rule'])&far)-own; s,r=hit[q['card'],'situation'],hit[q['card'],'rule']; R.append((q['card'],'both' if s and r else 'only situation' if s else 'only rule' if r else 'neither',sorted(leak),q['shown'],q['target'],c['rule']))
for k in('both','only rule','neither','only situation'): L=[x for x in R if x[1]==k]; print(k,len(L),'| rule holds a word of the other side only:',sum(bool(x[2]) for x in L))
if len(sys.argv)>1:
    for x in R:
        if x[1]=='only rule': print(x[0],x[2],'|',x[3],'->',x[4],'| RULE:',x[5])
n=[x for x in R if not x[2]]; print('links whose rule holds no such word',len(n),': situation',sum(x[1] in('both','only situation') for x in n),'with rule',sum(x[1] in('both','only rule') for x in n))
