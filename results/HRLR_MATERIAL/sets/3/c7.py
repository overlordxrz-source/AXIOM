"""one text serves all P problems of its kind: the part 'how well this text suits' is then partly common (share h) to the problems of the kind"""
from lib import *; import lib; t0=time.time()
def km(rng,shape,c,P,A,D,T,su,s=.10,h=0.,arms=(NE,)):
    z=rng.standard_normal(shape+(9,)); q=.45+L(c)+dev('all',s,z)+su*rng.standard_normal(shape+(1,)); a=ndtri(np.clip(q,.004,.996))[...,None,:]; u=rng.standard_normal(shape+(P,8)); g=rng.standard_normal(shape+(1,8))
    for i in arms: u[...,i]=h**.5*g[...,i]+(1-h)**.5*u[...,i]
    p=ndtr((a+D**.5*rng.standard_normal(shape+(P,1))+T**.5*u)/(1-D-T)**.5); return sum((rng.random(p.shape)<p) for _ in range(A)).sum(-2)/(P*A)
lib.kindmeans=km; TXT=(fa,FAR,PA,UN,DI,NE)
print('## kinds needed, 4 answers, world 1. columns: own texts | one near per kind, h=1 | all relatives once per kind, h=.5 | h=1')
for P in(1,2,4,8):
    for c in 'BCEF':
        o=[need(c,P,4,W1,mom=(.45+L(c),lib.moments(c,P,4,W1,h=h,arms=ar)[1])) for h,ar in((0,(NE,)),(1.,(NE,)),(.5,TXT),(1.,TXT))]
        print(P,c,o,f'[{time.time()-t0:.0f}s]',flush=True)
# control: the biggest of these with right/wrong answers
K=need('B',4,4,W1,mom=(.45+L('B'),lib.moments('B',4,4,W1,h=1.,arms=TXT)[1])); print('right/wrong at B, 4 per kind, h=1, K',K,direct(4,3000,K,'B',4,4,W1,h=1.,arms=TXT))
# first step with 60 kinds: number of kinds read from the width
mu,S=.45+L('B'),moments('B',1,4,W1)[1]; true=need('B',1,4,W1,mom=(mu,S)); rng=np.random.default_rng(3); X=rng.multivariate_normal(mu,S,(4000,60)); one=X[...,PA]-X[...,UN]
r1=one.var(1,ddof=1)/(S[PA,PA]+S[UN,UN]-2*S[PA,UN]); prs=[(PA,UN)]+[(a,b) for a in(PA,FAR,DI) for b in(no,ra,fa)]; r2=np.mean([(X[...,a]-X[...,b]).var(1,ddof=1)/(S[a,a]+S[b,b]-2*S[a,b]) for a,b in prs],0)
g=np.arange(100,1300,50); pw=np.array([bell(mu,S,int(k),6000)[0] for k in g])
for n,r in(('one comparison',r1),('mean width of ten comparisons',r2)): Kk=np.maximum(60,true*r); print('60 kinds first,',n,': number read off, middle 95%%: %.0f to %.0f (true %d); chance of the wanted verdict on average %.3f'%(*np.quantile(Kk,[.025,.975]),true,np.interp(Kk,g,pw).mean()))
