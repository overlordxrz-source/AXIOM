"""STRIP1, beside: without texts that hold a field word (registered); other looks (after the result).  python3 -B strip1_beside.py"""
import json,collections,itertools
from strip1 import O,verdict,test,ARMS
Q=json.load(open(O+'questions2.json'))['Q']; H={a:set(v) for a,v in json.load(open(O+'hits.json')).items()}; F={x['n'] for x in json.load(open(O+'flags.json')) if x['flag']}; card={q['q']:q['card'] for q in Q}
def adds(keep):
    c={card[q] for q in keep}; add={a:{x:0 for x in c} for a in ARMS if a!='D1'}
    for a in add:
        for q in (H[a]-H['D1'])&keep: add[a][card[q]]+=1
    return add
A=set(card); P=lambda n,K:print(n,len(K),'questions |',{a:len(H[a]&K) for a in ARMS},'| beyond D1',{a:len((H[a]-H['D1'])&K) for a in ARMS if a!='D1'},'| %s; build against D2 %d:%d p %.4f; against reworded %d:%d p %.4f'%((verdict(adds(K))[0],)+verdict(adds(K))[2]+verdict(adds(K))[3]))
P('all',A); P('stripped text without a field word',A-F); P('with one',A&F)
B=lambda x,y:'%d:%d p %.4f'%test({c:sum(1 for q in A if card[q]==c and q in H[x]) for c in set(card.values())},{c:sum(1 for q in A if card[q]==c and q in H[y]) for c in set(card.values())},sorted(set(card.values())))
print('three names against three names: build over D1',B('build','D1'),'| D1 over build',B('D1','build'),'| reworded over D1',B('reworded','D1'),'| build over reworded',B('build','reworded'),'| our rule over build',B('ourrule','build'),'| our rule over D1',B('ourrule','D1'))
print('found by build, by neither D1, D2 nor reworded:',len(H['build']-H['D1']-H['D2']-H['reworded']),'| by D2 only of these four',len(H['D2']-H['D1']-H['build']-H['reworded']),'| by reworded only',len(H['reworded']-H['D1']-H['D2']-H['build']),'| by none of all five',len(A-set().union(*H.values())))
print('union of D1 and one more:',{a:len(H['D1']|H[a]) for a in ARMS if a!='D1'},'of',len(A))
