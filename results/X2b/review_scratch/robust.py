"""Robust use of the same solver: fit it to random sub-samples, keep the unrefuted one that best predicts the other observed entries."""
import sys;sys.path.insert(0,sys.argv[1])
import numpy as np, mysym as M,time
t0=time.process_time()
for name,m,sub,tries in(('near1',691,120,15),('near1',230,120,15),('near48',921,56,600)):
    acc=[]
    for t in range(40 if name=='near1' else 8):
        rng=np.random.default_rng([5,t,m]);T=M.rel(M.base(name,rng),rng);idx=rng.choice(2304,m,replace=False);v=T.ravel();h=np.ones(2304,bool);h[idx]=False;b=(-1,None)
        for _ in range(tries):
            r,p=M.solve(T,rng.choice(idx,sub,replace=False))
            if not r and (p[idx]==v[idx]).mean()>b[0]: b=((p[idx]==v[idx]).mean(),p)
        acc.append((b[1]==v)[h].mean() if b[1] is not None else 0)
    print(name,m,'sub',sub,'tries',tries,'held mean %.3f min %.3f'%(np.mean(acc),min(acc)),'>=.9:',sum(a>=.9 for a in acc),'of',len(acc),'cpu',round(time.process_time()-t0),flush=True)
