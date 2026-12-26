import sys; from worlds import *
import collections,random
J=L.J; M={m['id']:m for m in J('KNOWN1/merged.json')}; WW=J('KNOWN1/mix_key.json'); s2f=J('KNOWN1/second_to_first.json'); S={s2f[m['id']]:m for m in J('KNOWN1/merged_second.json')}
Lk={str(i):{str(x['n']):x for x in J(f'KNOWN1/links_{i}.json')} for i in(1,2,3)}; k=J('KNOWN1/cards2/key.json')
print('entries',len(M),len(S),'keys',list(M[next(iter(M))].keys()))
good=lambda m:not m['reserved'] and not m['needs_time'] and m['own'] and m['exact'] and m['field_a']!=m['field_b']
cond=lambda i:WW[i]['who'] in Lk and good(M[i]) and not S[i]['reserved'] and not S[i]['needs_time']
U=[i for i in M if cond(i)]; print('used entries',len(U),'| exact in the SECOND merger among them',sum(bool(S[i].get('exact')) for i in U),'own in second',sum(bool(S[i].get('own')) for i in U),'fields differ in second',sum(S[i]['field_a']!=S[i]['field_b'] for i in U))
def uf(E):
    p={}
    def f(x):
        p.setdefault(x,x)
        while p[x]!=x: x=p[x]
        return x
    for i in E: p[f('1'+M[i]['label'])]=f('2'+S[i]['label'])
    return f
f0=uf(U); lawof={i:f0('1'+M[i]['label']) for i in U}; used={f0(x) for x in ['1'+M[i]['label'] for i in U]}
_,_,laws,_,_=L.material()
rw=[i for i in M if WW[i]['who'] in Lk]
for nme,E in (('all real entries',rw),('entries with both exact',[i for i in rw if M[i]['exact'] and S[i]['exact']]),('first exact',[i for i in rw if M[i]['exact']])):
    f1=uf(E); g=collections.defaultdict(set)
    for i in U:
        if lawof[i] in laws: g[f1('1'+M[i]['label'])].add(lawof[i])
    print(nme,len(E),': laws of the plan that would be ONE law:',[sorted(v) for v in g.values() if len(v)>1],'| sum',sum(len(v)-1 for v in g.values()))
# field conflicts of one name
fl=collections.defaultdict(set)
for i in U:
    x=Lk[WW[i]['who']][WW[i]['src']]
    for s in 'ab': fl[(lawof[i],L.norm(x['side_'+s]))].add(M[i]['field_'+s])
print('names with two fields in one law',[(a,b) for a,b in fl.items() if len(b)>1])
print('lost cards:')
bad={k['cards'][c]['label'] for c in list(k['out'])+list(k['arguable'])}
for c in L.material()[3]:
    i=k['cards'][c]['entry']; print(' ',c,i,M[i]['label'],'|',S[i]['label'],'| in U',cond(i),{q:M[i][q] for q in('reserved','needs_time','own','exact')},{q:S[i].get(q) for q in('reserved','needs_time','own','exact')},'law out',f0('1'+M[i]['label']) in {f0('1'+b) for b in bad},M[i]['field_a'],'/',M[i]['field_b'])
