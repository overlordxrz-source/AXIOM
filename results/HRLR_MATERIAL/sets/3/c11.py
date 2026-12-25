"""one text serves all P problems of its kind: the part 'how well this text suits' is then partly common (share h) to the problems of the kind"""
from lib import *; import lib; t0=time.time()
def km(rng,shape,c,P,A,D,T,su,s=.10,h=0.,arms=(NE,)):
    z=rng.standard_normal(shape+(9,)); q=.45+L(c)+dev('all',s,z)+su*rng.standard_normal(shape+(1,)); a=ndtri(np.clip(q,.004,.996))[...,None,:]; u=rng.standard_normal(shape+(P,8)); g=rng.standard_normal(shape+(1,8))
    for i in arms: u[...,i]=h**.5*g[...,i]+(1-h)**.5*u[...,i]
    p=ndtr((a+D**.5*rng.standard_normal(shape+(P,1))+T**.5*u)/(1-D-T)**.5); return sum((rng.random(p.shape)<p) for _ in range(A)).sum(-2)/(P*A)
lib.kindmeans=km; TXT=(fa,FAR,PA,UN,DI,NE)
print('## kinds needed, 4 answers, world 1. columns: own texts | one near per kind, h=1 | all relatives once per kind, h=.5 | h=1')
print('## as c7, but old split of chance (T .185) and agent 2 world: own | shared h=.5 | shared h=1')
for n,W in(('old split',WO),('world 2',W2)):
    for P in(2,4):
        for c in 'ABCEF': print(n,P,c,[need(c,P,4,W,mom=(.45+L(c),lib.moments(c,P,4,W,h=h,arms=TXT)[1])) for h in(0,.5,1.)],f'[{time.time()-t0:.0f}s]',flush=True)
