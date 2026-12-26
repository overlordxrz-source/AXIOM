from own import *; import time
# (1) which first queries, by grid size: is '1/3 weights move the first query' real?
def forced(kd,l,k,g,t=None):
    N=Game(kd,l,k,g,t);return ' '.join('%.3f'%(float(N.Q[(),i])/N.v) for i in range(N.n)),N
for n,K,gs in ((5,3,(8,16,24,40,60)),(5,4,(6,12,18,24)),(4,3,(8,20,40,60)),(5,2,(12,60,120))):
    for nm,l in (('w 1/2',half(n)),('w 1/3',geo(n,1/3)),('w 2/3',geo(n,2/3))):
        for m in gs:
            t0=time.time();r,N=forced('ins',l,K,np.linspace(0,1,m+1)); print(f'n={n} K={K} {nm} grid {m+1:3d} v={N.v:.6f} first {N.first()} loss by first query: {r}',flush=True)
# (2) questions, other sizes, fine grids
for n,K,m in ((3,1,120),(4,1,120),(5,1,120),(6,1,120),(5,2,120),(6,2,60),(4,3,60),(5,3,40)):
    for kd in ('ins','rec','sum','mix'):
        r,N=forced(kd,half(n),K,np.linspace(0,1,m+1)); print(f'n={n} K={K} {kd} grid {m+1} first {N.first()} {r}')
# known threshold
for n,K,m in ((4,1,120),(5,2,60),(5,3,30)):
    for t in (.05,.1,.3,.5,.7,.9):
        r,N=forced('tau',half(n),K,np.linspace(0,1,m+1),t); print(f'n={n} K={K} tau {t} first {N.first()} {r}')
