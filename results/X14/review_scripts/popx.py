"""matching, 6 new populations x 6 seeds (separates network seed from population), own surfaces; the populations' samplers are the project's newpop"""
import sys; sys.path.insert(0,sys.argv[1]); from own import *
sys.path.insert(0,'experiments/x14'); from x14 import newpop
import align as AL
F=blind.FAMILIES; K=list(F); P=[newpop(i) for i in range(6)]; ALLP=[pop]+P
import itertools
H=[(p,s) for p in itertools.permutations(range(3)) for s in itertools.product((1,-1),repeat=3)]
def selfgap(f):
    r=np.random.default_rng(1); x=f(r,40000); u=(np.arange(64)+.5)/64; q=np.quantile(x,u,0); o=[]
    for p,s in H[1:]:
        y=.5+(x[:,list(p)]-.5)*np.array(s); o.append(np.abs(np.quantile(y,u,0)-q).mean())
    return min(o)
print('population: distance from practised; own asymmetry (0 = symmetric)'); print([(round(getattr(f,'gap',0),3),round(selfgap(f),3)) for f in ALLP])
T=np.zeros((7,6,4)); N=('true','none','met','ref')
for s in range(6):
    nets=[load(f'results/X14/net/{s}_{n}.pt') for n in N[:3]]+[load(f'results/X12/net/{s}_true.pt')]
    for w,law in enumerate(ALLP):
        v=[]
        for i in range(12):
            for j in range(i):
                r=np.random.default_rng([557,s,i,j]); I,J=Sur(F[K[i]](r),r,orient(r),law),Sur(F[K[j]](r),r,orient(r),law); x=law(r,64); zi,zj=I(x),J(x); v.append([rank(phi(n,zi,I.U),phi(n,zj,J.U)).mean() for n in nets])
        T[w,s]=np.mean(v,0)
for w in range(7): print('practised' if w==0 else f'new{w-1}',dict(zip(N,T[w].mean(0).round(1))),'true-none',ci(T[w,:,0]-T[w,:,1]))
d=(T[1:,:,0]-T[1:,:,1]).mean(1); print('true-none over POPULATIONS (6), seeds averaged:',ci(d),d.round(1)); d=(T[1:,:,2]-T[1:,:,1]).mean(1); print('met-none over populations',ci(d))
