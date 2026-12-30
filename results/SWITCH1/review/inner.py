"""Who sits in the inner ring? Leaks between halves; make-up by the whole numbers."""
import numpy as np
A,B=[np.load(f'results/SWITCH1/{h}.npz') for h in ('practice','test')]
PA={'sort':('merge','counting'),'smallest k':('heap','split'),'find text':('naive','skip'),'common part':('side_by_side','gallop'),'find in tree':('level_by_level','deep_first'),'compare':('greedy','matches'),'store a set':('bitmap','gaps')}
print('LEAK: test files with an identical block of rows in practice')
for p in PA:
    key=lambda Z:np.column_stack([Z[p+'|cost'],Z[p+'|x']])
    a={r.tobytes() for r in key(A)}; k=key(B); hit=np.array([r.tobytes() in a for r in k]); f=B[p+'|file']; per=[hit[f==u].mean() for u in np.unique(f)]
    _,cn=np.unique(k,axis=0,return_counts=True); print(f'{p:<14} rows {len(k)} same row in practice {hit.mean():.3f}  files with >half rows {sum(x>.5 for x in per)}  repeated rows within test {1-len(cn)/len(k):.3f}  exact draws', end=' ')
    w=list(B[p+'|ways']); c=B[p+'|cost']; i,j=[w.index(x) for x in PA[p]]; print(f'{np.mean(c[:,i]==c[:,j]):.3f}')
def g(p):
    c=B[p+'|cost']; w=list(B[p+'|ways']); i,j=[w.index(x) for x in PA[p]]; n=list(B[p+'|names']); X=B[p+'|x']; return np.log2(c[:,j]/c[:,i]),{a:X[:,q] for q,a in enumerate(n)},c[:,i],c[:,j],B[p+'|field']
def tab(p,v,cuts,rings=((0,.025),(.025,.1),(.1,.4),(.4,.8))):
    d,x,a,b,f=g(p); print('\n',p,'by',v,'  (share of ring, first method wins)')
    for lo,hi in zip(cuts[:-1],cuts[1:]):
        print(f'  {v} {lo}..{hi-1:<5}',end='')
        for r0,r1 in rings:
            m=(abs(d)>r0)&(abs(d)<=r1); q=m&(x[v]>=lo)&(x[v]<hi); print(f'  {q.sum()/m.sum():.2f} {np.mean(d[q]>0) if q.sum() else np.nan:.2f} ({q.sum()})',end='')
        print()
tab('smallest k','k',[1,2,3,4,6,11,31,401]); tab('smallest k','n',[8,50,100,200,300,401]); tab('find in tree','depth',[1,2,3,4,5,6]); tab('find text','m',[2,3,4,6,10,25])
for p in ('smallest k','find in tree','find text'):
    d,x,a,b,f=g(p); m=(abs(d)<=.025)&(d!=0); print(p,'inner: median costs',np.median(a[m]),np.median(b[m]),'abs difference quantiles',np.quantile(abs(a-b)[m],[.1,.25,.5,.75,.9]), 'field',{u:round(float(np.mean(f[m]==u)),2) for u in np.unique(f)})
d,x,a,b,f=g('smallest k'); 
for r0,r1 in ((0,.025),(.025,.1),(.1,.4),(.4,.8)):
    m=(abs(d)>r0)&(abs(d)<=r1); one=b==x['n']+3; print('smallest k ring',r1,'split ends after ONE pass (cost n+3):',round(one[m].mean(),3),'heap wins then',round(np.mean(d[m&one]>0),2),' heap cost/n',np.quantile((a/x['n'])[m],[.1,.5,.9]).round(2))
