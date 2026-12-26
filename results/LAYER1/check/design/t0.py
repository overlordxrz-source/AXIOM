import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_b')
from sim import *
t=time.time(); V=run(world(0,None,.45),2,1,None); print(verdict(V),time.time()-t)
t=time.time(); V=run(world(0,None,.45),0,1,None,variant(extra=REWORD)); print(verdict(V),share(V,'reworded',DEC).mean(),time.time()-t)
