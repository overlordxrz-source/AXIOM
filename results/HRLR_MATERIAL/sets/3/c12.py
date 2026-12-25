from lib import *; import lib; t0=time.time(); G3=(FAR,PA,UN); TXT=(fa,FAR,PA,UN,DI,NE)
def km(rng,shape,c,P,A,D,T,su,s=.10,h=0.,r=0.,base=.45):
    """r: part of the text luck that far, package and unpaired have in common (same far example); h: part that is common to all problems of the kind (one text for all)"""
    z=rng.standard_normal(shape+(9,)); a=ndtri(np.clip(base+L(c)+dev('all',s,z)+su*rng.standard_normal(shape+(1,)),.004,.996))[...,None,:]
    def luck(sh): v=rng.standard_normal(sh+(8,)); w=rng.standard_normal(sh); v[...,G3]=r**.5*w[...,None]+(1-r)**.5*v[...,G3]; return v
    u=luck(shape+(P,)); g=luck(shape+(1,)); 
    for i in TXT: u[...,i]=h**.5*g[...,i]+(1-h)**.5*u[...,i]
    p=ndtr((a+D**.5*rng.standard_normal(shape+(P,1))+T**.5*u)/(1-D-T)**.5); return sum((rng.random(p.shape)<p) for _ in range(A)).sum(-2)/(P*A)
lib.kindmeans=km
def K(c,P,W,A=4,**k): b=k.get('base',.45); return need(c,P,A,W,mom=(b+L(c),lib.moments(c,P,A,W,**k)[1]))
print('## common text luck r = 0 / .5 / 1, four answers, every problem its own texts')
for n,W in(('world 1',W1),('world 2',W2),('old split',WO)):
    for P in(1,2):
        for c in 'BCEF': print(n,P,c,[K(c,P,W,r=r) for r in(0,.5,1)],f'[{time.time()-t0:.0f}s]',flush=True)
print('## one text for all problems of a kind, h=.5 and 1, with r=1')
for n,W in(('world 1',W1),('world 2',W2),('old split',WO)):
    for P in(2,4): print(n,P,{c:[K(c,P,W,r=1.,h=h) for h in(.5,1.)] for c in 'BC'},f'[{time.time()-t0:.0f}s]',flush=True)
print('## solver that solves 25 of 100 with nothing (instead of 45), and 65; world 1, 1 per kind, four answers / one')
for b in(.25,.45,.65): print(b,{c:(K(c,1,W1,base=b),K(c,1,W1,A=1,base=b)) for c in 'BCEF'},f'[{time.time()-t0:.0f}s]',flush=True)
k=K('B',1,WO,r=1.); print('right/wrong check: B, old split, r=1, K',k,direct(9,4000,k,'B',1,4,WO,r=1.))
