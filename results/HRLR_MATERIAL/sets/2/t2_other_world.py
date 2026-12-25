"""Independent program, nothing shared with core.py: another world for right/wrong, plain loop over runs, scipy's own t interval.
World 2: 20% of the problems are always solved, 30% never, the rest are 'swing' problems solved with a chance drawn from a Beta
(new for each problem and arm: text suits problem). Kind deviations either normal or LOPSIDED (1 kind in 5 gets +14.1, the others -3.5 points: same sd 7.07 per arm)."""
import numpy as np, time
from scipy.stats import ttest_1samp
arms=dict(nothing=0,random=1,false=2,far=3,package=4,unpaired=5,dictionary=6,near=7)
lead={'A':[0,0,0,3,7,0,3,10],'B':[0,0,0,3,7,3,3,10],'C':[0,0,0,2,5,2,2,10],'D':[0,0,0,5,10,5,5,10],'E':[0,0,0,0,0,0,0,10],'F':[0,0,0,0,0,0,0,5]}
rng=np.random.default_rng(2024)
def run(case,K,P,R,lop,conc=3.5):
    dev=np.where(rng.random((K,8))<.2,14.142,-3.5355) if lop else rng.normal(0,7.0711,(K,8))
    m=.45+(np.array(lead[case])+dev)/100
    ps=np.clip((m-.2)/.5,.01,.99)
    typ=rng.random((K,P)); chance=rng.beta(conc*ps[:,None,:],conc*(1-ps[:,None,:]),(K,P,8))
    chance=np.where((typ<.2)[...,None],1.,np.where((typ>.7)[...,None],0.,chance))
    y=(rng.binomial(R,chance)/R).mean(1)*100
    def ci(a,b):
        c=ttest_1samp(y[:,arms[a]]-y[:,arms[b]],0).confidence_interval(.95); return c.low,c.high
    ctl=['nothing','random','false']; beat3=lambda a:all(ci(a,c)[0]>0 for c in ctl)
    p3=beat3('package')
    if beat3('far') or (p3 and ci('package','unpaired')[0]>0): return 0
    if p3: return 1
    best=max(ctl,key=lambda c:y[:,arms[c]].mean())
    small=lambda a:ci(a,best)[0]<=0 and ci(a,best)[1]<5
    if ci('near','random')[0]>0 and small('package') and small('far') and small('dictionary'): return 2
    return 3
t=time.time()
for lop in (0,1):
    for case,K,P,R in(('A',54,8,4),('C',179,8,4),('F',87,8,4),('B',173,8,1),('E',192,4,1),('A',593,1,1)):
        n=2500; v=np.bincount([run(case,K,P,R,lop) for _ in range(n)],minlength=4)/n
        print('lopsided' if lop else 'normal  ',case,f'{P}x{R}','K',K,dict(zip(('pass','open','stop','undecided'),(100*v).round(1).tolist())),'%.0fs'%(time.time()-t),flush=True)
