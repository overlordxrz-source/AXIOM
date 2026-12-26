import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_b')
from sim import *
with ctx() as P:
    t=time.time()
    J={('even',a):even(1,a) for a in(.3,.45,.6)}; J|={('world',a):world(1,None,a) for a in(.6,.8,1.)}
    J|={('kinds',k,a):world(1,np.random.default_rng(3).integers(0,k,nl)[law],a) for k in(8,16) for a in(.45,.8)}
    for n,V in many(P,J,0,2,'reword').items(): print(n,fmt(verdict(V)),'reworded %.3f'%share(V,'reworded',DEC).mean(),'| first place trained %.3f'%share(V,'trained',DEC,1).mean(),flush=True)
    print(time.time()-t)
