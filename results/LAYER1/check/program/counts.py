import sys,os,collections,itertools,json,re
sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_a/w/experiments/layer')
import layer1 as L, numpy as np, random
X,law,field,C,N=L.frame()
M={m['id']:m for m in L.J('KNOWN1/merged.json')}; W=L.J('KNOWN1/mix_key.json')
Lk={str(i):{str(x['n']):x for x in L.J(f'KNOWN1/links_{i}.json')} for i in(1,2,3)}
who=collections.defaultdict(set); ent=collections.defaultdict(set)
nm={L.norm(x['name']):x['i'] for x in X}
for i,m in M.items():
    if W[i]['who'] not in Lk: continue
    x=Lk[W[i]['who']][W[i]['src']]
    for s in 'ab':
        q=nm.get(L.norm(x['side_'+s]))
        if q is not None: who[q].add(W[i]['who']); ent[q].add(i)
print('authors per situation',collections.Counter(tuple(sorted(who[i])) for i in range(len(X))))
print('entries per situation',collections.Counter(len(ent[i]) for i in range(len(X))))
A=np.array([[bool(who[i]&who[j]) for j in range(len(X))] for i in range(len(X))])
E=np.array([[bool(ent[i]&ent[j]) for j in range(len(X))] for i in range(len(X))])
np.save(S:=os.path.dirname(os.path.abspath(__file__))+'/author.npy',np.array([int(sorted(who[i])[0]) for i in range(len(X))]))
json.dump([sorted(ent[i]) for i in range(len(X))],open(os.path.dirname(S)+'/entries.json','w'))
U=np.triu(np.ones_like(A),1).astype(bool); same=law[:,None]==law[None]; oth=field[:,None]!=field[None]
print('all cross pairs: true partners %d, same author share %.3f | non partners same author %.3f'%((same&oth&U).sum(),A[same&oth&U].mean(),A[~same&oth&U].mean()))
print('true partners in one entry %.3f'%E[same&oth&U].mean())
# weights as in within: law weight n-1
sames=(same&oth); nn=np.bincount(law)[law]; pp=np.bincount(law,sames.sum(1))[law]; w=np.where(pp>0,(nn-1)/np.maximum(pp,1),0)[:,None]*sames
print('weighted share same author %.3f same entry %.3f'%((w*A).sum()/w.sum(),(w*E).sum()/w.sum()))
rows=[]
for sp in range(4):
  for fo in range(5):
    r=random.Random(1000*sp+7); test=L.split(range(law.max()+1),5,r)[fo]; te=[i for i in range(len(law)) if law[i] in test]; q=[(c[s],c[t],c['card'],c['decides']) for c in C if c['law'] in test for s,t in('ab','ba')]
    ends={x for z in q for x in z[:2]}; tr=np.array([i for i in range(len(law)) if law[i] not in test and not L.twins(N,i,ends)]); lt,ft=law[tr],field[tr]
    assert not set(lt)&set(law[te]); assert not any(L.twins(N,i,ends) for i in tr); 
    removed=sum(law[i] not in test for i in range(len(law)))-len(tr)
    inner=[np.array([l in v for l in lt]) for v in L.split(sorted(set(lt.tolist())),3,r)]
    def pc(l,f,Aa=None,Ee=None):
        s=(l[:,None]==l[None])&(f[:,None]!=f[None]); n=np.bincount(l)[l]; p=np.bincount(l,s.sum(1))[l]; w=np.where(p>0,(n-1)/np.maximum(p,1),0)[:,None]*s
        return s.sum()//2, sum(np.bincount(l)[k]>1 and s[l==k].any() for k in set(l)), (s.any(1)).sum(), (w*A[np.ix_(tr[Aa],tr[Aa])]).sum()/w.sum()
    al=np.ones(len(tr),bool); R=[pc(lt,ft,al)]+[pc(lt[~v],ft[~v],~v) for v in inner]
    T=[]
    for j in range(5):
        g=np.random.default_rng([sp,j,fo]); sh=lt.copy()
        for f in np.unique(ft): k=np.where(ft==f)[0]; sh[k]=sh[g.permutation(k)]
        T.append([pc(sh,ft,al)]+[pc(sh[~v],ft[~v],~v) for v in inner])
    T=np.array(T).mean(0); R=np.array(R)
    # near-twins between train and test in names beyond tested ends
    rem2=sum(L.twins(N,i,te) for i in tr)
    # inner twins
    tw=sum(L.twins(N,tr[i],tr[~v]) for v in inner for i in np.where(v)[0])
    rows.append([len(tr),len(te),len(q),removed,rem2,tw,*R[0],*T[0],*R[1:].mean(0),*T[1:].mean(0)])
rows=np.array(rows,float); names='tr te q removed_by_twins twins_of_nonend_test_situations_in_train inner_twins | full true: pairs laws anchors sameauthor | full shuf: same | inner true | inner shuf'
print(names); np.set_printoptions(suppress=True,precision=3,linewidth=200)
print(rows.mean(0)); print(rows.min(0)); print(rows.max(0))
