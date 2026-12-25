"""Where does 450 come from, and what does the new pass rule do to it alone? One problem per kind, four answers, unless said."""
import numpy as np; t0=__import__('time').time()
src=open('old_t1_size.py').read().split("print('check at")[0]; ns={}; exec(src,ns)
print('## old program: true leads over nothing that really arrive (package, far, dictionary, near), its own 60,000 kinds')
for l in(.05,.07,0):
    mu,C=ns['kinds'](1,l,.10,'same',tries=4); print('lead',l,'arrives as',np.round(100*(mu[[0,5,6,4]]-mu[1]),2),'sd package-nothing %.1f, near-random %.1f points'%(100*(C[0,0]+C[1,1]-2*C[0,1])**.5,100*(C[4,4]+C[2,2]-2*C[4,2])**.5))
from lib import *
OLD=dict(kind='old')
print('## old world (D.63 T.185 luck.185; three forms move as a block, nothing else moves), near +7, my program')
R={}
for n,c in(('all three forms +5, unpaired 0',(0,0,0,5,5,0,5,7)),('all three forms +7, unpaired 0',(0,0,0,7,7,0,7,7)),('useless',(0,0,0,0,0,0,0,7))):
    w='stop' if n=='useless' else 'pass'; mm=moments(c,1,4,WO,**OLD); mm=(.45+L(c),mm[1])
    print(f'{n:36s} old rule {need(c,1,4,WO,w=w,mom=mm,rk=dict(which="old"))}  new rule {need(c,1,4,WO,w=w,mom=mm)}   [{time.time()-t0:.0f}s]',flush=True)
print('## old split of chance, but all pairs spread by 10 as the sheet says')
for n,c in(('package 7 far 3 unpaired 0 (A), near 7',(0,0,0,3,7,0,3,7)),('package 7 far 3 unpaired 3 (B), near 7',(0,0,0,3,7,3,3,7)),('package 5 far 2 unpaired 2 (C), near 7',(0,0,0,2,5,2,2,7)),('useless, near 5',(0,0,0,0,0,0,0,5)),('useless, near 7',(0,0,0,0,0,0,0,7)),('useless, near 10',(0,0,0,0,0,0,0,10))):
    w='stop' if n.startswith('useless') else 'pass'; o=[]
    for W in(WO,W1,W2): mm=(.45+L(c),moments(c,1,4,W)[1]); o.append((need(c,1,4,W,w=w,mom=mm,rk=dict(which='old')),need(c,1,4,W,w=w,mom=mm)))
    print(f'{n:40s} (old rule, new rule): old split {o[0]}  agent 1 {o[1]}  agent 2 {o[2]}  [{time.time()-t0:.0f}s]',flush=True)
