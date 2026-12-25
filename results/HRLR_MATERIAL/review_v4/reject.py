"""T3 'Rejecting holds'. Threshold keeps 9 of 10 true links found (first ten of 150). False = the best of the pool lies above the threshold when the true one is out.
Model G (graded): likeness of the true one ~ N(mu,1), of the 149 others ~ N(0,1). Model L (lock-in): in a share q the true one stands far out (8), else it looks like the others.
Infinite data, so these are the true shares; the rule asks: under 50 for A, and A lower than the rival."""
import numpy as np
rng=np.random.default_rng(6); N=60000
oth=np.sort(rng.normal(size=(N,149)),1)[:,::-1]; ten=oth[:,9]; mx=np.sort(rng.normal(size=(N,150)),1)[:,-1]
def meas(true):
    f=true>ten; thr=np.quantile(true[f],.1); return f.mean(),(true>oth[:,0]).mean(),(mx>thr).mean()
print('graded: mu, found in first ten, true one is first, wrong acceptances')
for mu in (0,.5,1,1.5,2,2.5,3,3.5,3.75,4,4.5): print(f'  {mu:4.2f}  found {meas(rng.normal(mu,1,N))[0]:.0%}',*(f'{x:.0%}' for x in meas(rng.normal(mu,1,N))[1:]))
print('lock-in: q, found, first, wrong acceptances')
for q in (.1,.2,.3,.4,.5,.6,.7,.8): 
    t=np.where(rng.random(N)<q,8,rng.normal(size=N)); print(f'  {q:.2f}',*(f'{x:.0%}' for x in meas(t)))
