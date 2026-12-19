"""POST HOC timing check for E7: the run's clock times were taken on a heavily loaded machine. Same code paths, one process.
Reports training seconds per step (600 steps) and seconds per problem (all label counts, as the scorer pools them)."""
import sys,time,numpy as np,torch
sys.path.insert(0,'experiments/x9'); import amortise as A
rng=np.random.default_rng(1); net,lab,sec=A.train(0,torch.arange(16384),600); cpu0=time.process_time(); T={'search':[],'net':[]}
qa,qb=A.items(rng,400),A.items(rng,400)
for p in range(60):
    w,l=A.evidence(torch.tensor([int(rng.integers(80000))]),rng,64)
    for c in A.C:
        with torch.no_grad():
            t=time.perf_counter(); net(w[:,:c],l[:,:c],torch.cat([qa,qb])[None]); T['net'].append(time.perf_counter()-t)
            t=time.perf_counter(); A.allsign(w[0,:c],l[0,:c]).float().sum(1); T['search'].append(time.perf_counter()-t)
s,n=np.median(T['search']),np.median(T['net']); tr=sec/600*12000
print('train s/step',round(sec/600,4),'-> 12,000 steps',round(tr),'s'); print('median s per problem: search',round(s,5),'net',round(n,5)); print('break-even problems',round(tr/(s-n)))
