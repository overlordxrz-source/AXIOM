"""STRIP1 with the 78 names that a fault of the reader had lost.  python3 -B strip1_repaired.py
First marks stay for every name that a grader had seen; grader 5 decides only the lost ones (a: decides). b: grader 5 for all names of the 36 questions."""
import json
from strip1 import O,verdict,test,ARMS
J=lambda f:json.load(open(O+f))
Q=J('questions2.json')['Q']; card={q['q']:q['card'] for q in Q}; old={a:set(v) for a,v in J('hits.json').items()}; K=J('items5_key.json'); G={x['item']:set(map(int,x['same'])) for x in J('grader_5/grades.json')}
assert set(G)==set(map(int,K)) and all(s<=set(range(1,len(K[str(i)]['names'])+1)) for i,s in G.items())
I={}; S={}
for x in J('items_key.json'):
    if x['kind']=='link': I[x['q']]=x
V={}
for g in(1,2,3,4):
    for v in J(f'grader_{g}/grades.json'): V.setdefault(v['item'],[]).append(set(map(int,v['same'])))
same=n=arm_same=arms=0
for i,k in K.items():
    x=I[k['q']]; first=set.intersection(*V[x['item']]); told={(b,nm):(j+1 in first) for j,(b,nm) in enumerate(x['names'])}
    for j,(b,nm,w) in enumerate(k['names']):
        if w=='old': n+=1; same+=told[(b,nm)]==(j+1 in G[int(i)])
print(f'grader 5 against the first marks on names both saw: {same} of {n} alike')
A={a:set(s) for a,s in old.items()}; B={a:{q for q in s if q not in {k["q"] for k in K.values()}} for a,s in old.items()}; lost={a:0 for a in ARMS}; hit={a:0 for a in ARMS}
for i,k in K.items():
    for j,(b,nm,w) in enumerate(k['names']):
        h=j+1 in G[int(i)]
        if w=='new': lost[b]+=1; hit[b]+=h
        if h: B[b].add(k['q'])
        if h and w=='new': A[b].add(k['q'])
print('lost names',lost,'of these on target',hit)
def show(n,H,keep=None):
    keep=keep or set(card); add={a:{c:0 for c in {card[q] for q in keep}} for a in ARMS if a!='D1'}
    for a in add:
        for q in (H[a]-H['D1'])&keep: add[a][card[q]]+=1
    v=verdict(add); u=test(add['ourrule'],add['D2'],sorted(add['D2'])); w=test(add['ourrule'],add['reworded'],sorted(add['D2']))
    print(n,len(keep),{a:len(H[a]&keep) for a in ARMS},'beyond D1',{a:len((H[a]-H['D1'])&keep) for a in ARMS if a!='D1'},v[0],'| build:D2 %d:%d p %.3f | build:reworded %d:%d p %.3f'%(v[2]+v[3]),'| our rule:D2 %d:%d p %.3f'%u,'| our rule:reworded %d:%d p %.3f'%w)
show('as first counted',old); show('a repaired',A); show('b grader 5 for the 36',B); F={x['n'] for x in J('flags.json') if x['flag']}; show('a, stripped text without a field word',A,set(card)-F)
E=lambda a:len(A[a]-set().union(*(A[b] for b in ARMS if b!=a))); print('found by one way only',{a:E(a) for a in ARMS},'| by none',len(set(card)-set().union(*A.values())))
