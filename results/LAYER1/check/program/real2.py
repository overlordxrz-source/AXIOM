"""L.one unmodified, own evaluation: choices per arm, per card against per law.   real2.py WORLD SEED NSH [k=v]"""
from worlds import *; import collections; from multiprocessing import get_context
def heavy(g,s=.7):                                              # a law part as in yes, a few huge heavy-tailed components, very unequal scales
    A=yes(g,s); sc=np.exp(g.normal(size=600)*1.5); A=A*sc; j=g.choice(600,8,replace=False); A[:,j]+=2000*g.standard_t(1.5,size=(n,8))/10; return A
W['heavy']=heavy
nm,seed,ns=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); kw={k:float(v) for k,v in (z.split('=') for z in sys.argv[4:])}; g_=G(states(nm,seed,3,**kw))
with get_context('fork').Pool(4) as P: Z=P.map(L.one,[(s,f,ns,g_) for s in range(4) for f in range(5)],chunksize=1)
dec={c['card'] for c in C if c['decides']}; cl={c['card']:c['law'] for c in C}; V={a:collections.defaultdict(list) for a in Z[0][0]}
for o,_,_ in Z:
    for a in o:
        for (c,x),(rk,m) in o[a].items():
            if c in dec: V[a][c].append(rk<=5)
pc=lambda a:np.array([np.mean(V[a][c]) for c in sorted(dec)])
def pl(a):
    D=collections.defaultdict(list)
    for c in sorted(dec): D[cl[c]].append(np.mean(V[a][c]))
    return np.array([np.mean(D[l]) for l in sorted(D)])
sh=[a for a in V if a.startswith('shuffled')]
for nme,f in(('per card',pc),('per law',pl)): print(nm,seed,kw,nme,'trained %.3f untrained %.3f step0 %.3f shuffled %.3f max %.3f | ps %.3f pu %.4f p0 %.4f'%(f('trained').mean(),f('untrained').mean(),f('trained step 0').mean(),np.mean([f(a).mean() for a in sh]),max(f(a).mean() for a in sh),(1+sum(f(a).mean()>=f('trained').mean()-1e-12 for a in sh))/(1+len(sh)),L.flip(f('trained')-f('untrained')),L.flip(f('trained')-f('trained step 0'))))
c=lambda A:dict(sorted(collections.Counter((z[1][a][2],z[1][a][3]) for z in Z for a in A).items()))
print('  chosen (size, shrinkage): trained',c(['trained']),'| untrained',c(['untrained']),'| shuffled',c(sh),flush=True)
