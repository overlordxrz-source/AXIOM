import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_b')
from sim import *; import sim, kinds
KD=np.array(kinds.KIND)
s0="p=[i for i,z in enumerate(te) if field[z]!=field[x] and (law[z]!=law[x] or z==y)]"; assert s0 in SRC
def wk():
    s=SRC.replace(s0,s0[:-1]+" and KD[law[z]]==KD[law[x]]]"); d=dict(L.__dict__); d['KD']=KD; exec(s,d); return d['one']
sim.VAR['kind']=wk()
def pct(P,A,splits):
    """same maps, partner ranked only among situations of the same kind of law: share of them placed behind the partner, .5 by chance"""
    R=P.map(work,[('kind',A,None,0,s,f) for s in range(splits) for f in range(5)],chunksize=1); V={}; siz=[]
    for o,_,_ in R:
        for a,D in o.items():
            for (c,x),(rk,n) in D.items():
                if n>1: V.setdefault(a,{}).setdefault(c,[]).append((n-rk)/(n-1)); siz.append(n)
    g=lambda a:np.array([np.mean(V[a][c]) for c in sorted(DEC) if c in V[a]]); T,U=g('trained'),g('untrained'); return 'among its own kind: links %d, pool median %d, trained %.3f untrained %.3f, trained above .5 p %.4f, above untrained p %.4f'%(len(T),np.median(siz),T.mean(),U.mean(),L.flip(T-.5,4000),L.flip(T-U,4000))
if __name__=='__main__':
  with ctx() as P:
    t=time.time()
    for s in range(3):
        for nm,A in((f'only my 7 kinds, seed {s}',world(400+s,KD[law],.8)),(f'law itself, seed {s}',world(400+s,None,.6))):
            V=many(P,{nm:A},19,2)[nm]; print(nm,fmt(verdict(V)),'|',pct(P,A,2),'%.0fs'%(time.time()-t),flush=True)
