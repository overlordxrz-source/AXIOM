import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_b')
from sim import *; import sim; from e5 import half,wall,bylaw,CA
def even3(seed,a,a0,f=.5,D=600):
    g=np.random.default_rng(seed+777); n=len(law); M=g.normal(size=(D,D))/np.sqrt(D)*np.exp(-np.arange(D)/150)[:,None]; A=np.zeros((n,3,D),np.float32)
    for s in range(3): A[:,s]=(f*g.normal(size=(field.max()+1,D))[field]+g.normal(size=(n,D))+(a if s else a0)*g.normal(size=(nl,D))[law])@M
    return A
def gain3(V): 
    d=(share(V,'trained',DEC)-share(V,'untrained',DEC))-(share(V,'trained step 0',DEC)-share(V,'untrained step 0',DEC)); return 'V3 asked as gain inside minus gain at step 0: %+.3f p %.4f'%(d.mean(),L.flip(d,4000))
if __name__=='__main__':
  with ctx() as P:
    t=time.time()
    for s in range(3):
        A=world(500+s,None,.55)
        for key in('orig','fam','drop'): V=many(P,{0:A},0,4,key)[0]; print(f'law in the quiet part .55, seed {s}, folds {key}',fmt(verdict(V)),'%.0fs'%(time.time()-t),flush=True)
    for s in range(6):
        V=many(P,{0:even3(600+s,.38,.38)},0,2)[0]; print(f'same law in step 0 and inside, seed {s}',fmt(verdict(V)),gain3(V),flush=True)
    for s in range(3):
        V=many(P,{0:even3(620+s,.38,.25)},0,2)[0]; print(f'law clearer inside, nothing to learn, seed {s}',fmt(verdict(V)),gain3(V),'%.0fs'%(time.time()-t),flush=True)
    for s in range(8):
        A=half(700+s,.8,.25); V=many(P,{0:A},0,2)[0]; W=merge(P.map(wall,[(A,sp,f) for sp in range(2) for f in range(5)],chunksize=1)); T,U=bylaw(W,'trained'),bylaw(W,'untrained')
        print(f'moderate gain, seed {s}: 71 links',fmt(verdict(V)),'| every law, all pairs without a shared stem: laws %d trained %.3f untrained %.3f sd %.3f p %.4f'%(len(T),T.mean(),U.mean(),np.std(T-U),L.flip(T-U,4000)),'%.0fs'%(time.time()-t),flush=True)
