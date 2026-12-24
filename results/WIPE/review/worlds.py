"""Real functions behind the names: is 'fresh random order' at chance 1, and does a statement-reading order pass the flat world?"""
import numpy as np
m,L=8,6; M=m**L; W=np.stack(np.unravel_index(np.arange(M),(m,)*L),1)
def outs(fs,x): # all chains applied to inputs x
    v=np.repeat(np.array(x)[None],M,0)
    for k in range(L): v=fs[W[:,k][:,None],v]
    return v
P=31
for name in ('random functions','random permutations','permutations, 2 of 8 commute','additions mod 31'):
  R=[];S=[]
  for life in range(20):
    r=np.random.default_rng([1,life])
    if name=='random functions': fs=r.integers(0,P,(m,P))
    elif name=='additions mod 31': fs=(np.arange(P)[None]+r.integers(1,P,m)[:,None])%P
    else:
      fs=np.stack([r.permutation(P) for _ in range(m)])
      if 'commute' in name:
        c=r.permutation(P); fs[0]=c; fs[1]=c[c]
    x=r.choice(P,4,replace=False) if 'x4' else None
    o=outs(fs,x); key=o@(P**np.arange(4)); u,inv,cnt=np.unique(key,return_inverse=True,return_counts=True)
    t=r.integers(0,M,40)                      # flat: every chain equally likely
    K=cnt[inv[t]]
    pos=np.array([np.flatnonzero(inv[r.permutation(M)]==inv[a])[0]+1 for a in t])   # random order, stops at the first fitting chain
    R.append(pos.mean()/((M+1)/2)); S.append(np.median(K))
  print('%-32s fresh random order / chance: mean %.3f [%.3f, %.3f] | below .7 in %d of 20 | median number of fitting chains %.0f'%(name,np.mean(R),min(R),max(R),sum(a<.7 for a in R),np.median(S)),flush=True)
# a learned table 'feature of the statement -> last part', one possibility per step, unique solutions in the bookkeeping of WIPE
# parts with different ranges: last part j writes only values v with v%8==j. Practice: 200 uniform solved chains, then the chains are wiped, only the table stays.
r=np.random.default_rng(5); fs=np.stack([r.integers(0,4,P)*8+j for j in range(m)]) % 32
P2=32; fs=np.stack([r.integers(0,4,P2)*8+j for j in range(m)])
A=[]
for life in range(20):
  r=np.random.default_rng([2,life]); 
  def feat(c):
    v=0
    for k in W[c]: v=fs[k,v]
    return v
  tab=np.ones((P2,m))
  for c in r.integers(0,M,200): tab[feat(c),W[c][-1]]+=1
  co=[]
  for c in r.integers(0,M,40):
    s=tab[feat(c)][W[:,-1]]; tie=r.random(M); k=s[c]; co.append(1+(s>k).sum()+((s==k)&(tie<tie[c])).sum())
  A.append(np.mean(co)/((M+1)/2))
print('order read off the statement by a learned table (one possibility per step, target chain itself must be hit): flat cost/chance mean %.3f max %.3f'%(np.mean(A),max(A)))
