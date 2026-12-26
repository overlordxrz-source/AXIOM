import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_b')
from sim import *
has={c['card'] for c in C if c['decides'] and K.SS[c['law']]}; no=DEC-has
def evenp(seed,a,place,f=.5,D=600):
    g=np.random.default_rng(seed+777); n=len(law); M=g.normal(size=(D,D))/np.sqrt(D)*np.exp(-np.arange(D)/150)[:,None]; p=np.unique(place,return_inverse=True)[1]; A=np.zeros((n,3,D),np.float32)
    for s in range(3): A[:,s]=(f*g.normal(size=(field.max()+1,D))[field]+g.normal(size=(n,D))+(a if s else 0)*g.normal(size=(p.max()+1,D))[p])@M
    return A
F=np.array(FAM); siz=collections.Counter(FAM)
if __name__=='__main__':
  with ctx() as P:
    t=time.time(); J={}
    for s in range(3):
        J[f'cousins share one place, spread over all directions, {s}']=evenp(300+s,.38,F[law])
        pl=np.array([F[l] if siz[F[l]]>1 else 1000+i for i,l in enumerate(law)]); J[f'only cousin families have a place (quiet part), {s}']=world(320+s,np.unique(pl,return_inverse=True)[1],.8)
    for n,A in J.items():
        for key in('orig','fam','drop'):
            V=many(P,{n:A},0,4,key)[n]; d=[share(V,'trained',c).mean()-share(V,'untrained',c).mean() for c in(has,no)]
            print(n,'|',key,fmt(verdict(V)),'| gain of links with a strict cousin %+.3f, without %+.3f'%tuple(d),'%.0fs'%(time.time()-t),flush=True)
