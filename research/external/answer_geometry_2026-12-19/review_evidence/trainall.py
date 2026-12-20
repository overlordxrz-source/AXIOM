import sys,numpy as np
from multiprocessing import Pool
import experiment as X
from pathlib import Path
O=Path(__file__).resolve().parent/'w'; O.mkdir(exist_ok=True)
CK=sorted(set(list(range(0,100,5))+list(range(100,300,20))+list(range(300,901,100))))
def mktable(world,wid):
    if world=='arithmetic': return X.table(False)
    T=X.table(False); r=np.random.default_rng([777,wid])
    for j in range(6):
        v=T[:,j]>=0; T[v,j]=r.permutation(T[v,j])
    return T
def run(a):
    world,seed=a
    T=mktable(world,seed); data=X.train_rows(T); P=X.init(seed)
    m=[np.zeros_like(p) for p in P]; v=[np.zeros_like(p) for p in P]; S=[];L=[]
    for n in range(901):
        l,G=X.loss_grad(P,data)
        if n in CK: S.append([p.copy() for p in P]); L.append(l)
        if n==900:break
        t=n+1
        for k,(p,g) in enumerate(zip(P,G)):
            m[k]=.9*m[k]+.1*g; v[k]=.999*v[k]+.001*g*g
            p-=.015*(m[k]/(1-.9**t))/(np.sqrt(v[k]/(1-.999**t))+1e-8)
    np.savez(O/f'{world}_{seed}.npz',T=T,ck=CK,loss=L,**{n:np.stack([s[i] for s in S]) for i,n in enumerate('EUWV')})
    print(world,seed,L[-1],flush=True)
if __name__=='__main__':
    with Pool(2) as p: p.map(run,[('arithmetic',s) for s in range(1000,1040)]+[('scrambled',s) for s in range(1000,1020)],chunksize=1)
