"""Can the numbers left after 19 pairs or 19 companions be certified on a table of realistic size?  Invented: 3,000 loops, 167 companions; every loop has a true pair (parts drawn with shares 1/rank) and accepts it with up to 12 'finer' substitutes per part."""
import sys,time,random
sys.dont_write_bytecode=True
import numpy as np
from left import left
from collections import Counter
R=np.random.default_rng(4); C=167
fin=[sorted(set(R.choice(C,R.integers(0,12),replace=False))|{a}) for a in range(C)]
for hub in(0,.6):
    w=1/np.arange(1,121); w/=w.sum(); sol=[]
    for _ in range(3000):
        a,b=R.choice(120,2,replace=False,p=w)
        if R.random()<hub: a=0; b=b if b else 1
        s={(int(min(x,y)),int(max(x,y))) for x in fin[a] for y in fin[b] if x!=y and R.random()<.5}|{(int(min(a,b)),int(max(a,b)))}; sol.append(s)
    print('hub share',hub,'| valid pairs per loop, mean',np.mean([len(s) for s in sol]),'| distinct sets',len({frozenset(s) for s in sol}),flush=True)
    for k in('pairs','parts'):
        t=time.time()
        try: print('  19 %s kept: loops left (found, certified) %s  %.0f s'%(k,left(sol,k,limit=90),time.time()-t),flush=True)
        except Exception as e: print('  %s: no answer in the time limit (%s) %.0f s'%(k,type(e).__name__,time.time()-t),flush=True)
