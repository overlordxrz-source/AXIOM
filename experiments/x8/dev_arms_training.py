import sys,time,numpy as np
sys.path.insert(0,'experiments/x8')
import arms, dsl, engine
from train_families import FAMILIES
rng=np.random.default_rng(99)
def mk(f): 
    t=time.time(); T=arms.Task(FAMILIES[f],f,rng); print(f,'task',round(time.time()-t,1),'s',flush=True); return T
libs={k:arms.Library(k,1) for k in('norel','rel','cooc','rand')}
for f in ('T1','T2','T7','T3','T4','T6','T5'):
    T=mk(f)
    t=time.time(); r=arms.search(T,(),''); print(' plain',{k:r[k] for k in('found','evals','false','size')},round(time.time()-t,1),flush=True)
    for k,L in libs.items():
        t=time.time(); b=L.bound(T.val[0]); r=arms.search(T,b,k,L.scorer()); 
        print(' ',k,len(b),{q:r[q] for q in('found','evals','false','size','scored','capped')},round(time.time()-t,1),'s',flush=True)
        if r['found']: L.add(r['prog'])
