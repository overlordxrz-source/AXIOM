"""Where grid.py (author) and myrules.py (mine) read the text differently, and how often it matters. grid.py is not run or changed; its two readings are rebuilt here from its source."""
import itertools as it, numpy as np
S='UBM'
# (1) T4: grid.py returns 'no verdict' first. Same inputs without the early return:
n=ov=0
for c,f,still,h,e in it.product(S,S,(1,0),S,S):
    v=[]; 
    if c!='U' and f!='U': v.append('no verdict')
    if f=='U' and still and h=='U': v.append('pass')
    if f=='U' and still and h=='B': v.append('label')
    if f==h=='B' and still and e=='B': v.append('idle')
    if f==h=='B' and still and e=='U': v.append('spare')
    n+=1; ov+=len(v)>1
print(f'T4 on the grid of grid.py: {n} outcomes, two verdicts at once {ov} (grid.txt prints 0, because of the early return)')
# (2) T4 idle: grid.py asks four things (follows b, still, holds b, emptied b); the text asks that ALL changes in three swaps, twice, end under 5
rng=np.random.default_rng(9); R=20000
for q in (.05,.15):
    se=100*(2*q*(1-q)/1200)**.5; z=rng.normal(size=(R,6))*se; lf=100*(2*q/4*(1-q/4)/1200)**.5; ls=100*(2*q/3*(1-q/3)/1200)**.5
    f=rng.normal(size=R)*lf; h=rng.normal(size=R)*ls; e=rng.normal(size=R)*lf
    B=lambda x,s:(x-1.98*s<=0)&(x+1.98*s<5)
    print(f'   truly idle, reruns change {q:.0%}: idle by grid.py {(B(f,lf)&B(h,ls)&B(e,lf)&(z[:,1]+1.98*se<5)).mean():.0%}, by the text {(B(f,lf)&B(h,ls)&B(e,lf)&(z+1.98*se<5).all(1)).mean():.0%}')
# (3) T1 stop: 'b' against ANY of the three (grid.py) or against the best one (text)
def two(g,near=10,K=120,a=4,R=6000):
    sd=100*((.165/a+.0225)/8)**.5; L=np.array([0,0,0,g,g,g,near],float); y=L+rng.normal(size=(R,K,7))*(50+sd**2)**.5
    def B(i,j): d=y[:,:,i]-y[:,:,j]; m=d.mean(1); w=1.98*d.std(1,ddof=1)/K**.5; return m-w>0,(m-w<=0)&(m+w<5)
    best=y[:,:,:3].mean(1).argmax(1); r=np.arange(R)
    U3=np.stack([B(3,j)[0] for j in range(3)]).all(0); nr=B(6,1)[0]
    anyb=[np.stack([B(i,j)[1] for j in range(3)]).any(0) for i in(3,4,5)]; bb=[np.stack([B(i,j)[1] for j in range(3)])[best,r] for i in(3,4,5)]
    return (~U3&nr&np.all(anyb,0)).mean(),(~U3&nr&np.all(bb,0)).mean()
for g in (0,2,3): print('T1, true gain',g,': stop by grid.py %.0f%%, by the text %.0f%%'%tuple(100*x for x in two(g)))
