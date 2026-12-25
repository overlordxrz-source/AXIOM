"""T5 first part, repair from the SAME arms: besides beating the five, the gain of both pieces over nothing must exceed the two single gains added
(both - first - second + nothing above 0). Same model as chances5.py."""
import numpy as np
rng=np.random.default_rng(55)
def run(mix,p0=.25,p1=.6,K=120,m=8,R=1500):
    q=rng.dirichlet(np.maximum(np.array(mix,float),1e-9)*8,(R,K)); u=rng.random((R,K,m)); c=q.cumsum(-1)
    t=(u[...,None]>c[:,:,None,:]).sum(-1).clip(0,3)     # 0 both,1 first,2 second,3 rest ; 'either' handled by mix5
    base=np.clip(p0+rng.normal(0,.12,(R,K,m)),.01,.95); up=np.clip(base+(p1-p0),.01,.98)
    two=lambda on:(rng.random((R,K,m,2))<np.where(on,up,base)[...,None]).any(-1).mean(-1)*100
    y=dict(b=two(t<3),f=two(t==1),s=two(t==2),fw=two(t==1),sw=two(t==2),n=two(t<0))
    U=lambda d:(d.mean(1)-1.98*d.std(1,ddof=1)/K**.5)>0
    H=np.stack([U(y['b']-y[j]) for j in('f','s','fw','sw','n')]).all(0)
    I=U(y['b']-y['f']-y['s']+y['n'])
    return H.mean(),(H&I).mean()
for n,mix,kw in (('USEFUL: 1 in 5 needs both',(.2,0,0,.8),{}),('USEFUL: 1 in 5 needs both, base .1',(.2,0,0,.8),dict(p0=.1,p1=.5)),('USEFUL: 3 in 10 need both',(.3,0,0,.7),{}),
   ('USEFUL: half need both',(.5,0,0,.5),{}),('USEFUL, mixed 2/5 both, 1/10, 1/10',(.4,.1,.1,.4),{}),
   ('NO JOINING 1/10, 1/10',(0,.1,.1,.8),{}),('NO JOINING 1/5, 1/5',(0,.2,.2,.6),{}),('NO JOINING half, half',(0,.5,.5,0),{})):
    h,hi=run(mix,**kw); print(f'{n:42s} helps as written {h:.0%}   with the added condition {hi:.0%}')
