"""T1 and T5 first part: chances of the verdicts in made-up models. All leads in points per 100 over 'nothing'.
T1: 120 kinds x 8 problems, 4 answers (or 1). Kinds differ by 10 points in every difference of two arms.
Noise per arm and kind: base chances Beta(.9,1.1) -> E p(1-p)=.165; per problem and arm an own wobble of 15 points."""
import numpy as np, collections
rng=np.random.default_rng(4)
Z=1.98
def st(d,ax=1):
    m=d.mean(ax); w=Z*d.std(ax,ddof=1)/d.shape[ax]**.5
    return m,m-w>0,(m-w<=0)&(m+w<5)          # mean, U, B
def T1(n=0,r=0,f=0,P=0,F=0,S=0,D=0,near=10,K=120,m=8,a=4,tau=10,R=6000):
    L=np.array([n,r,f,P,F,S,D,near],float)
    sd=100*((.165/a+.15**2)/m)**.5
    y=L+rng.normal(0,tau/2**.5,(R,K,8))+rng.normal(0,sd,(R,K,8))
    c=lambda i,j: st(y[:,:,i]-y[:,:,j])
    U=lambda i,j:c(i,j)[1]
    beat=lambda i:U(i,0)&U(i,1)&U(i,2)
    best=y[:,:,:3].mean(1).argmax(1)
    def Bbest(i):
        b=np.stack([c(i,j)[2] for j in range(3)],1); return b[np.arange(R),best]
    p,fa=beat(3),beat(4); second=fa|U(3,5)
    ps=p&second; op=p&~second; stop=~p&U(7,1)&Bbest(3)&Bbest(4)&Bbest(6)
    und=~(ps|op|stop)
    return dict(PASS=ps.mean(),open=op.mean(),STOP=stop.mean(),undecided=und.mean(),
        und_though_far_alone_beats_all=(und&fa).mean(), pass_only_by_shuffled=(ps&~fa).mean())
def show(t,**k):
    r=T1(**k); print(f'{t:98s}',' '.join(f'{a}={v:.0%}' for a,v in r.items()))
print('T1, 120 x 8, four answers unless said')
print('-- USEFUL')
show('author\'s case: package 5, far alone 2, shuffled 0 (worse than the example it contains)',P=5,F=2,S=0,D=2)
show('same, but shuffled package keeps what the bare example gives (2)',P=5,F=2,S=2,D=2)
show('same, shuffled 3 (example 2 + list of quantities 1)',P=5,F=2,S=3,D=2)
show('  same with 1 answer',P=5,F=2,S=2,D=2,a=1)
show('package 7, far 3, shuffled 3',P=7,F=3,S=3,D=3)
show('package 10, far 5, shuffled 5',P=10,F=5,S=5,D=5)
show('far alone 7, dictionary distracts: package 3, shuffled 1',P=3,F=7,S=1,D=0)
show('far alone 7, package 5, shuffled 2',P=5,F=7,S=2,D=0)
print('-- USELESS')
show('nothing helps, near relative +10',P=0,F=0,S=0,D=0)
show('nothing helps, near relative +5',P=0,F=0,S=0,D=0,near=5)
show('any example helps by 6 (random, false, far, package); near +12',r=6,f=6,P=6,F=6,S=6,D=0,near=12)
print('-- ONLY EXTRA TEXT HELPS (list of quantities +e), wrong pairing hurts by h; relative and right pairing give nothing')
for e in (6,12):
    for h in (0,2,3,4,5,8): show(f'e={e}, h={h}',P=e,F=0,S=e-h,D=e,near=12)
print('-- SMALL TRUE GAIN g of all three forms over the best; section 10 would say "no average gain"')
for g in (1,2,3,4): show(f'g={g}',P=g,F=g,S=g,D=g)
