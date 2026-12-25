"""How many kinds if the true lead is LARGE, and if the problems are ones the solver alone rarely solves? Checker's program (lib.py), its rule unchanged. One problem per kind, four answers, every text its own luck.
Leads: package x; far alone, control package and dictionary keep .4 x; near x+5; random and false 0. Spread of a true lead between kinds: 10 points, or half the lead if that is more."""
from lib import *; import lib,sys
W=(('world 1',W1),('world 2',W2),('old split',WO)); t0=time.time()
def kb(rng,shape,c,P,A,D,T,su,s=.10,base=.45):
    z=rng.standard_normal(shape+(9,)); q=np.clip(base+L(c)+dev('all',s,z)+su*min(1,base/.45)*rng.standard_normal(shape+(1,)),.004,.996); h=ndtri(q)[...,None,:]; u=rng.standard_normal(shape+(P,8))
    p=ndtr((h+D**.5*rng.standard_normal(shape+(P,1))+T**.5*u)/(1-D-T)**.5); return sum((rng.random(p.shape)<p) for _ in range(A)).sum(-2)/(P*A)
lib.kindmeans=kb
def go(c,w,A,s,b): m,S=lib.moments(c,1,A,w,s=s,base=b); return need(c,1,A,w,mom=(m,S),w='pass'),100*(m[PA]-m[0]),100*(m[PA]-m[UN])
for b in (.45,.10):
    for x in (7,10,15,20,30,40):
        c=(0,0,0,.4*x,x,.4*x,.4*x,x+5); s=max(.10,x/200) if b==.45 else max(.05,x/200); r=[go(c,w,4,s,b) for _,w in W]
        print(f'nothing solves {100*b:.0f}, true lead {x}, spread {100*s:.0f}: kinds needed',[a for a,_,_ in r],'| lead that arrives',[round(d,1) for _,d,_ in r],'| over the control',[round(e,1) for *_,e in r],f'[{time.time()-t0:.0f}s]',flush=True)
print('## chance of each verdict with 60 kinds, right/wrong answers, 4,000 runs (pass, open, stop, undecided)')
for b in (.45,.10):
    for x in (0,5,7,10,15,20,30):
        c=(0,0,0,.4*x,x,.4*x,.4*x,max(10,x+5)); s=max(.10,x/200) if b==.45 else max(.05,x/200); print(f'nothing solves {100*b:.0f}, true lead {x}:',{n:[round(float(v),2) for v in direct(5,4000,60,c,1,4,w,s=s,base=b)] for n,w in W},flush=True)
