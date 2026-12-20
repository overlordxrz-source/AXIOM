import json,numpy as np
from scipy import stats
D='results/X14/'; S=range(6)
A={w:[json.load(open(f'{D}A_{w}_{s}.json'))['rec'] for s in S] for w in('asym','sym','new')}
B=[json.load(open(f'{D}B_{s}.json'))['rec'] for s in S]
def ci(v,c=.95): v=np.asarray(v,float); h=stats.t.ppf(.5+c/2,len(v)-1)*stats.sem(v); return f'{v.mean():+.2f} [{v.mean()-h:+.2f},{v.mean()+h:+.2f}] seeds>0 {(v>0).sum()}/{len(v)}'
F=sorted({r['a'] for r in A['asym'][0]}|{r['b'] for r in A['asym'][0]})
def sd(w,n,q): return np.array([np.mean([r['r'][n][q] for r in A[w][s]]) for s in S])
names=[n for n in A['asym'][0][0]['r']]
print('records',[len(x) for x in A['asym']],len(B[0]))
for q in('match','acc'):
    print('==',q); 
    for n in names: print(f'{n:12s} asym {sd("asym",n,q).mean():6.2f}  new {sd("new",n,q).mean():6.2f} drop {ci(sd("asym",n,q)-sd("new",n,q))}')
    for a,b in(('true','none'),('true','none_c'),('true_c','none_c'),('true','same'),('true','same_c'),('true','untrained_c'),('true','gw'),('true','isomap'),('true','pca'),('ref','none'),('true','ref'),('true','met'),('met','none')): print(f'  {a}-{b}: {ci(sd("asym",a,q)-sd("asym",b,q))}   | new: {ci(sd("new",a,q)-sd("new",b,q))}')
# two-way bootstrap, own implementation: families resampled, pair weight = product; also a jackknife/variance formula
ix={f:i for i,f in enumerate(F)}
def M(w,a,b,q):
    X=np.zeros((6,12,12)); 
    for s in S:
        for r in A[w][s]: i,j=ix[r['a']],ix[r['b']]; v=(r['r'][a][q]-r['r'][b][q])/2; X[s,i,j]+=v; X[s,j,i]+=v
    return X
def two(X,nb=10000,seed=1):
    g=np.random.default_rng(seed); o=[]; off=1-np.eye(12)
    for _ in range(nb):
        f=g.integers(12,size=12); w=np.bincount(f,minlength=12); W=np.outer(w,w)*off; o.append((X[g.integers(6,size=6)].mean(0)*W).sum()/W.sum())
    return np.percentile(o,[2.5,97.5]).round(2), float(np.mean(np.array(o)<=0))
def fam(X): return {f:(round(X[:,i].sum(1).mean()/11,1),ci(X[:,i].sum(1)/11)) for f,i in ix.items()}
for w in('asym','new'):
  for a,b,q in(('true','none','match'),('true','gw','match'),('true','none_c','acc'),('true','gw','acc'),('true','isomap','acc'),('true_c','none_c','match')):
    X=M(w,a,b,q); print(w,a,b,q,'families+seeds',*two(X))
    if w=='asym':
        for f,v in fam(X).items(): print('    ',f,v[1])
        mn=X.mean(0)+np.diag([np.nan]*12); iu=np.triu_indices(12,1); print('     pairs with mean>0:',(mn[iu]>0).sum(),'of 66')
for n in('memory','memory_c'): 
    X=M('asym',n,'leak','match'); print(n,{f:round(50+X[:,i].sum(1).mean()/11,1) for f,i in ix.items()})
for q in('top1','assign'): print(q,{n:round(sd('asym',n,q).mean(),1) for n in('true','none','none_c','gw','met','ref')})
