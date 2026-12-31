from core import *
R=json.load(open(A+r"\ONEVIEW\pairs_5.json")); print(len(R)); rng=np.random.default_rng(99)
def ci(x): x=np.array(x,float); b=x[rng.integers(0,len(x),(20000,len(x)))].mean(1); return '%.4f [%.3f %.3f]'%(x.mean(),*np.quantile(b,[.025,.975]))
for a in('lot','twin','control'): print(a,ci([r[a][0]>0 for r in R]),ci([r[a][1] for r in R]),np.mean([r[a][0] for r in R]))
d=[(r['twin'][0]>0)-1*(r['control'][0]>0) for r in R]; print(ci(d),'lot',ci([(r['twin'][0]>0)-1*(r['lot'][0]>0) for r in R]))
nf=np.array([r['nf'] for r in R]);ne=np.array([r['near'] for r in R]); print('Lemma means twin',(nf**2/83328).mean(),'control',(nf*ne/83328).mean()); print('N quantiles',np.quantile(nf,[0,.1,.25,.5,.75,.9,1]),'ratio',np.quantile(ne/nf,[0,.05,.5,.95,1]))
d=np.array(d)
for lo,hi in((0,100),(100,200),(200,400),(400,1000),(1000,1e6)):
    k=(nf>=lo)&(nf<hi); print(lo,hi,k.sum(),'twin %.3f ctl %.3f'%(np.mean([r['twin'][0]>0 for r,z in zip(R,k) if z]),np.mean([r['control'][0]>0 for r,z in zip(R,k) if z])))
