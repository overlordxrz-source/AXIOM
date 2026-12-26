import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_b')
from sim import *
with ctx() as P:
    t=time.time()
    for s in range(4):
        kind=np.random.default_rng(50+s).integers(0,8,nl)
        for nm,A in((f'only 8 kinds of law, seed {s}',world(100+s,kind[law],.8)),):
            V=many(P,{nm:A},19,2)[nm]; print(nm,fmt(verdict(V)),'| first place: trained %.3f untrained %.3f'%(share(V,'trained',DEC,1).mean(),share(V,'untrained',DEC,1).mean()),'%.0fs'%(time.time()-t),flush=True)
    for s in range(4):
        nm=f'law visible to all alike, nothing to learn, seed {s}'; V=many(P,{nm:even(200+s,.38,f=.5)},19,2)[nm]; print(nm,fmt(verdict(V)),'%.0fs'%(time.time()-t),flush=True)
