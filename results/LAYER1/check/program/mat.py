import sys,os,collections,itertools,json,re
sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_a/w/experiments/layer')
import layer1 as L, numpy as np
X,C,laws,lost,N=L.material()
p=json.load(open(L.O+'plan.json'))
print('replay equal situations',p['situations']==X,'cards',p['cards']==C,'laws',p['laws']==laws)
print('lost',lost,len(C),sum(c['decides'] for c in C))
F=collections.Counter(x['field'] for x in X); print(F.most_common())
k=collections.Counter(x['law'] for x in X); print('sizes',sorted(k.values(),reverse=True)[:20])
print('laws with cards',len({c['law'] for c in C}),'deciding',len({c['law'] for c in C if c['decides']}))
print('cards per law',collections.Counter(collections.Counter(c['law'] for c in C if c['decides']).values()))
print('biggest laws', [(laws[l],n) for l,n in k.most_common(12)])
nf=collections.Counter(len({x['field'] for x in X if x['law']==l}) for l in k); print('fields per law',sorted(nf.items()))
# same names in several laws
nm=collections.defaultdict(set)
for x in X: nm[L.norm(x['name'])].add((x['law'],x['field']))
print('names in >1 law',[ (a,b) for a,b in nm.items() if len({z[0] for z in b})>1][:20], sum(len({z[0] for z in b})>1 for b in nm.values()))
print('names same law >1 field', sum(len(b)>1 and len({z[0] for z in b})==1 for b in nm.values()))
