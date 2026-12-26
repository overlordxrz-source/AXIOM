"""the UNMODIFIED test() on my worlds: real.py WORLD SEED NSH [k=v]"""
from worlds import *; import time
nm,seed,ns=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); kw={k:float(v) for k,v in (z.split('=') for z in sys.argv[4:])}
t=time.time(); print('=====',nm,'seed',seed,'shuffles',ns,kw,flush=True); y=L.test(G(states(nm,seed,3,**kw)),ns); print('V1',y,'%.0f s'%(time.time()-t),flush=True)
