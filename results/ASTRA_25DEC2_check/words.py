"""Astra's four-letter follow-up: what differs between the two sets, and is there a cleaner or smaller one?  python3 words.py"""
import itertools as it
from collections import Counter
adj=lambda S:Counter(w[i:i+2] for w in S for i in range(len(w)-1)); pos=lambda S:Counter((i,x) for w in S for i,x in enumerate(w))
place=lambda S,p:sorted(w.find(p) for w in S if p in w)
def diff(A,B): d=adj(A); d.subtract(adj(B)); return {k:v for k,v in sorted(d.items()) if v}
A,B=('abdc','cdba'),('adbc','cbda'); print("Astra's sets",A,B,'| same letters at the same places',pos(A)==pos(B),'| neighbours that differ (set 1 minus set 2)',diff(A,B))
print('  practised neighbours of abcd (ab bc cd): set 1',[p for p in('ab','bc','cd') if adj(A)[p]],'set 2',[p for p in('ab','bc','cd') if adj(B)[p]],'| place of ab in set 1',place(A,'ab'),'place of bc in set 2',place(B,'bc'))
W=[''.join(p) for p in it.permutations('abcd') if ''.join(p)!='abcd']
for m in(1,2,3,4):
    P={}
    for S in it.combinations(W,m):
        a=adj(S)
        if a['cd']==0 and (a['ab']>0)!=(a['bc']>0): P.setdefault(tuple(sorted(pos(S).items())),[]).append(S)
    out=[]
    for G in P.values():
        for S in G:
            if adj(S)['ab']==0: continue
            for T in G:
                if adj(T)['bc'] and adj(T)['bc']==adj(S)['ab']: d=diff(S,T); out.append((sum(abs(v) for v in d.values()),place(S,'ab')!=place(T,'bc'),S,T,d))
    out.sort(key=lambda z:(z[0],z[1])); print('four letters, no cd in either set,',m,'words a side: designs',len(out)); [print('   ',*z[2:],'| neighbours that differ',z[0],'| pair at the same place',not z[1]) for z in out[:3]]
print('three letters, the letter left out held fixed:')
for t,(p,q) in {'c left out':(('abd','dab','bda'),('adb','dba','bad')),'a left out':(('bcd','dbc','cdb'),('cbd','dcb','bdc'))}.items(): print('  ',t,p,q,'same letters at the same places',pos(p)==pos(q),'| ab',adj(p)['ab'],adj(q)['ab'],'bc',adj(p)['bc'],adj(q)['bc'],'cd',adj(p)['cd'],adj(q)['cd'],'| differ',diff(p,q))
