import json,collections,itertools,sys,math
sys.path[:0]=['/Users/overlord/Projects/AXIOM/experiments/layer','/Users/overlord/Projects/AXIOM/experiments/known']
import layer1 as L
X,C,laws,lost,N=L.material()
P=json.load(open('/Users/overlord/Projects/AXIOM/results/LAYER1/plan.json'))
print('plan same as rebuilt', P['situations']==X, P['cards']==C, P['laws']==laws)
pr=[(a,b) for a,b in itertools.combinations(range(len(X)),2) if X[a]['law']==X[b]['law']]
cf=[(a,b) for a,b in pr if X[a]['field']!=X[b]['field']]; sf=[(a,b) for a,b in pr if X[a]['field']==X[b]['field']]
print('cross-field pairs',len(cf),'same-field pairs',len(sf))
print('cross-field pairs sharing a stem',sum(bool(N[a]&N[b]) for a,b in cf),'jaccard>=.5',sum(len(N[a]&N[b])*2>=len(N[a]|N[b]) for a,b in cf))
print('same-field pairs sharing a stem',sum(bool(N[a]&N[b]) for a,b in sf))
print('laws with same-field pairs',len({X[a]['law'] for a,b in sf}))
n=collections.Counter(x['law'] for x in X); dec=[c for c in C if c['decides']]
print('deciding laws with exactly 2 situations',sum(n[l]==2 for l in {c['law'] for c in dec}),'of',len({c['law'] for c in dec}))
print('all laws with 2',sum(v==2 for v in n.values()))
# seen-law arm: other members of the same law that are no twins of either end
ok=0
for c in dec:
    o=[i for i in range(len(X)) if X[i]['law']==c['law'] and i not in(c['a'],c['b']) and not L.twins(N,i,(c['a'],c['b']))]
    fs={X[i]['field'] for i in o}
    ok+=len(fs)>1
print('deciding links with other, non-twin members in at least two fields',ok)
w=sum(v*(v-1)/2 for v in n.values()); 
big=n.most_common(8); print('largest laws',[(laws[l],k) for l,k in big])
cp=collections.Counter(X[a]['law'] for a,b in cf); print('share of cross pairs in 8 largest',sum(v for _,v in cp.most_common(8))/len(cf))
b={i:j for j,q in enumerate(P['batches']) for i in q}; print('batches',collections.Counter(len(q) for q in P['batches']),'same law in a call',sum(b[x]==b[y] for x,y in pr))
