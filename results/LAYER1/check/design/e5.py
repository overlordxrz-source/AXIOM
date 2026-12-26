import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_b')
from sim import *
import itertools
# every cross-field pair without a shared stem, in every law, as a question; averaged per law
PA=[(a,b) for a,b in itertools.combinations(range(len(X)),2) if law[a]==law[b] and field[a]!=field[b] and not N[a]&N[b]]
CA=[dict(card=f'p{a}_{b}',a=a,b=b,law=int(law[a]),decides=True) for a,b in PA]
def half(seed,a,frac=.5,f=.5,D=600):
    """as `even`, but law sits only in a part of the directions: something moderate can be learned"""
    g=np.random.default_rng(seed+777); n=len(law); M=g.normal(size=(D,D))/np.sqrt(D); sc=np.exp(-g.permutation(D)/150); m=(g.random(D)<frac)*1.; A=np.zeros((n,3,D),np.float32)
    for s in range(3): A[:,s]=((f*g.normal(size=(field.max()+1,D))[field]+g.normal(size=(n,D))+(a if s else 0)*g.normal(size=(nl,D))[law]*m)*sc)@M
    return A
def wall(a): A,s,f=a; return L.one((s,f,0,(A,law,field,CA,N,None,None)))
def bylaw(V,a,laws=None):
    d=collections.defaultdict(list); m={c['card']:c['law'] for c in CA}
    for c,r in V[a].items(): d[m[c]].append(np.mean(np.array(r)<=5))
    return np.array([np.mean(d[l]) for l in sorted(d)])
if __name__=='__main__':
  print('laws with such a pair',len({c['law'] for c in CA}),'pairs',len(CA))
  with ctx() as P:
    t=time.time()
    J={(fr,a):half(5,a,fr) for fr,a in((.5,.6),(.35,.7),(.7,.5),(.25,.8))}
    for n,V in many(P,J,0,2).items(): print('law in a part of the directions',n,fmt(verdict(V)),'%.0fs'%(time.time()-t),flush=True)
