import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_b')
from e4 import *
if __name__=='__main__':
  with ctx() as P:
    t=time.time()
    for a in(.5,.6):
        for s in range(2):
            A=evenp(330+s,a,F[law])
            for key in('orig','fam'):
                V=many(P,{0:A},19,2,key)[0]; d=[share(V,'trained',c).mean()-share(V,'untrained',c).mean() for c in(has,no)]
                print(f'cousins share one place, strength {a}, seed {s} | {key}',fmt(verdict(V)),'| gain of links with a strict cousin %+.3f, without %+.3f'%tuple(d),'%.0fs'%(time.time()-t),flush=True)
