"""T5, first part: six arms, two tries each, solved = either try right; 120 kinds x 8 problems, none picked.
Problem types: 'both' = only the two pieces together help; 'one' = only the first piece matters; 'two' = only the second; rest = nothing helps.
p0 = chance per try without help, p1 = with the needed piece(s). Kinds differ in their mix (Dirichlet, strength 8)."""
import numpy as np
rng=np.random.default_rng(5)
def run(mix,p0=.25,p1=.6,K=120,m=8,R=1500,near=True):
    mix=np.array(mix,float); q=rng.dirichlet(np.maximum(mix,1e-9)*8,(R,K))        # kinds differ
    u=rng.random((R,K,m)); c=q.cumsum(-1); t=(u[...,None]>c[:,:,None,:]).sum(-1).clip(0,3)   # 0 both,1 one,2 two,3 rest
    base=np.clip(p0+rng.normal(0,.12,(R,K,m)),.01,.95); up=np.clip(base+(p1-p0),.01,.98)
    P=lambda on: np.where(on,up,base)
    both=P(t<3); a=P(t==1); b=P(t==2); no=base
    two=lambda p: (rng.random((R,K,m,2))<p[...,None])
    A=dict(both=two(both),first=two(a),second=two(b),first_wrong=two(a),second_wrong=two(b),nothing=two(no))
    y={k:v.any(-1).mean(-1)*100 for k,v in A.items()}
    y['one try each']=(A['first'][...,0]|A['second'][...,0]).mean(-1)*100            # third version's rival, from the same answers
    y['all four tries']=(A['first'].any(-1)|A['second'].any(-1)).mean(-1)*100
    def s(j):
        d=y['both']-y[j]; mm=d.mean(1); w=1.98*d.std(1,ddof=1)/K**.5; return mm-w>0,(mm-w<=0)&(mm+w<5)
    riv=['first','second','first_wrong','second_wrong','nothing']
    U=np.stack([s(j)[0] for j in riv]); B=np.stack([s(j)[1] for j in riv])
    best=np.stack([y[j].mean(1) for j in riv]).argmax(0)
    H=U.all(0); S=~H&B[best,np.arange(R)]&near
    e=s('one try each'); g=s('all four tries')
    return H.mean(),S.mean(),(~H&~S).mean(),(H&e[0]).mean(),(H&g[0]).mean(),{k:round(float(v.mean()),1) for k,v in y.items()}
print('mix = share of problems that need: both, only first, only second, neither')
for n,mix,kw in (('USEFUL: 1 in 5 needs both',(.2,0,0,.8),{}),('USEFUL: 1 in 5 needs both, base .1',(.2,0,0,.8),dict(p0=.1,p1=.5)),
  ('USEFUL: 1 in 10 needs both',(.1,0,0,.9),{}),('USEFUL: half need both',(.5,0,0,.5),{}),
  ('USEFUL, mixed: 1 in 5 both, 1 in 10 first, 1 in 10 second',(.2,.1,.1,.6),{}),
  ('USEFUL, mixed: 2 in 5 both, 1 in 10 first, 1 in 10 second',(.4,.1,.1,.4),{}),
  ('USELESS: nothing helps',(0,0,0,1),{}),('USELESS: only the first piece ever matters',(0,.4,0,.6),{}),
  ('NO JOINING: 1 in 10 needs first, 1 in 10 second',(0,.1,.1,.8),{}),
  ('NO JOINING: 1 in 5 needs first, 1 in 5 second',(0,.2,.2,.6),{}),
  ('NO JOINING: half first, half second',(0,.5,.5,0),{})):
    h,s,u,e,g,y=run(mix,**kw); print(f'{n:62s} helps={h:.0%} stop={s:.0%} undecided={u:.0%} | helps if also above "one try each"={e:.0%}, above "either piece, all four tries"={g:.0%} | {y}')
