"""KNOWN1, stage 2, the rest (rule of 26 December, 03:37): all eleven batches are counted, without the stop at 75.  python3 -B known2_full.py"""
import sys; sys.argv=['x','none']
import json,collections
from known2 import count
R='../../results/KNOWN1/'; k=json.load(open(R+'cards2/key.json')); K=k['cards']; ar=set(k.get('arguable',())); out=set(k.get('out',()))
A=[{x['card']:x for x in json.load(open(f'{R}answers/batch_{b}.json'))} for b in range(1,12)]
count(k['order'],K,A,out,ar,goal=10**6)      # the word it prints is meaningless without the stop
ok=lambda x:x['stated']==x['same']==x['answers']==1
r=[(c,A[v['batch']-1][c]) for c,v in K.items() if v['label'] not in('true','false') and c not in out]
for lo,hi in((1,7),(8,11)):
    q=[(c,x) for c,x in r if lo<=K[c]['batch']<=hi]; h=[c for c,x in q if ok(x)]; print(f'batches {lo} to {hi}: checked {len(q)}, hold {len(h)} ({len(h)/len(q):.2f}), without arguable {len([c for c in h if c not in ar])}')
h=[c for c,x in r if ok(x)]; f=[c for c in h if c not in ar]
print(f'hold {len(h)} of {len(r)}, without arguable {len(f)} | times 22/24: {len(f)*22/24:.1f} -> {"ENOUGH" if len(f)*22/24>=75 else "NOT ENOUGH"} | times .74: {len(f)*.74:.1f} -> {"FIRM" if len(f)*.74>=75 else "NOT FIRM"} (firm needs {75/.74:.1f})')
print('fails',dict(collections.Counter('+'.join(w for w in('stated','same','answers') if x[w]!=1) for c,x in r if not ok(x))),'| arguable that hold',len(h)-len(f))
