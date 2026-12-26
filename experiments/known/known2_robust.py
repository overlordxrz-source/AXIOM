"""KNOWN1, stage 2: how much the verdict leans on the merger, the checker and the audit (looked at after the result).  python3 -B known2_robust.py"""
import sys; sys.argv=['x','none']
import json,random,collections
R='../../results/KNOWN1/'; k=json.load(open(R+'cards2/key.json')); K=k['cards']; skip=set(k['out'])|set(k['arguable'])
A={}
for b in range(1,12):
    for x in json.load(open(f'{R}answers/batch_{b}.json')): A[x['card']]=x
ok=lambda x:x['stated']==x['same']==x['answers']==1
real=[c for c,v in K.items() if v['label'] not in('true','false') and c not in k['out']]; f=[c for c in real if c not in k['arguable'] and ok(A[c])]
back=json.load(open(R+'second_to_first.json')); fwd={v:q for q,v in back.items()}; S={m['id']:m for m in json.load(open(R+'merged_second.json'))}; F={m['id']:m for m in json.load(open(R+'merged.json'))}
g=lambda c:S.get(fwd.get(K[c]['entry']) or back.get(K[c]['entry']),{}).get('label')
L=[g(c) for c in f]; print('second merger: cards',len(f),'without a match',L.count(None),'different rules',len(set(L)-{None})); D=len(set(L)-{None})+L.count(None)
print('  joined there:',[[F[K[c]['entry']]['label'] for c in f if g(c)==l] for l,q in collections.Counter(L).items() if l and q>1])
print('  times 22/24: %.1f, times .74: %.1f'%(D*22/24,D*.74))
late=[c for c in real if K[c]['batch']>7]; r=sum(c in f for c in late)/len(late); n=len(real); print('if every checker were as strict as those of batches 8 to 11: %.0f of %d, times 22/24: %.1f'%(r*n,n,r*n*22/24))
B=[[c for c in real if K[c]['batch']==b] for b in range(1,12)]; z=random.Random(1); X=[]
for _ in range(20000):
    q=[z.choice(B) for _ in B]; s=sum(c in f for b in q for c in b)/sum(map(len,q))*n; X.append(s*z.betavariate(22+.5,2+.5))
X.sort(); print('checkers drawn again and audit share uncertain: middle %.0f, 95%% from %.0f to %.0f, at least 75 in %.2f'%(X[10000],X[500],X[19500],sum(x>=75 for x in X)/len(X)))
print('who named them:',collections.Counter(len({key for key in [k0['who'] for i,k0 in json.load(open(R+'mix_key.json')).items() if k0['who']!='planted' and F.get(i,{}).get('label')==K[c]['label']]}) for c in f),'(number of the three collectors that named the rule)')
