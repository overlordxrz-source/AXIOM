"""Answer geometry. Run python experiment.py with NumPy and SciPy installed.
All files are written next to this script. No downloads or pretrained weights.
"""
import os
for var in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:
    os.environ[var]='1'
from pathlib import Path
import numpy as np
import scipy
from scipy.stats import spearmanr
import csv,json,hashlib
OUT=Path(__file__).resolve().parent
N,H=21,48
MOV=np.array([1,2,3,-1,-2,-3])
STEPS=900
SEEDS=range(5)
SAVES=(0,50,150,450,STEPS)

def table(scramble):
    T=np.arange(N)[:,None]+MOV
    T[(T<0)|(T>=N)]=-1
    if scramble:
        r=np.random.default_rng(23891)
        for j in range(len(MOV)):
            v=T[:,j]>=0
            T[v,j]=r.permutation(T[v,j])
    return T

def train_rows(T):
    a,u=np.where(T>=0)
    b=T[a,u]
    k,v=np.where(T[b]>=0)
    return a[k],u[k],b[k],v,T[b[k],v]

def paths(T,d):
    rng=np.random.default_rng([18021,d])
    inv=[np.argwhere(T==i) for i in range(N)]
    state=np.zeros((N*100,d+1),int)
    state[:,-1]=np.repeat(np.arange(N),100)
    move=np.empty((N*100,d),int)
    for j in reversed(range(d)):
        for i in range(N):
            w=np.where(state[:,j+1]==i)[0]
            state[w,j],move[w,j]=inv[i][rng.integers(len(inv[i]),size=len(w))].T
        assert np.array_equal(T[state[:,j],move[:,j]],state[:,j+1])
    return state,move

def init(seed):
    r=np.random.default_rng([seed,8821])
    return [r.normal(0,s,shape) for shape,s in [((N,H),.30),((6,H),.30),((H,H),1/np.sqrt(H)),((H,N),1/np.sqrt(H))]]

def loss_grad(P,data):
    a,u,b,v,c=data
    E,U,W,V=P
    x=E[a]
    y=np.tanh(x@W+U[u])
    z=np.tanh(y@W+U[v])
    f=np.vstack([y,z])
    target=np.r_[b,c]
    logits=f@V
    l=logits-logits.max(1,keepdims=True)
    prob=np.exp(l)
    prob/=prob.sum(1,keepdims=True)
    idx=np.arange(len(target))
    loss=-np.log(prob[idx,target]).mean()
    prob[idx,target]-=1
    prob/=len(idx)
    dy,dz=np.split(prob@V.T,2)
    dz=dz*(1-z*z)
    dy=(dy+dz@W.T)*(1-y*y)
    dU=np.zeros_like(U)
    dE=np.zeros_like(E)
    np.add.at(dE,a,dy@W.T)
    np.add.at(dU,u,dy)
    np.add.at(dU,v,dz)
    return loss,[dE,dU,x.T@dy+y.T@dz,f.T@prob]

def gradient_check():
    P=init(20)
    X=train_rows(table(False))
    l,G=loss_grad(P,X)
    r=np.random.default_rng(0)
    for p,g in zip(P,G):
        for _ in range(4):
            ix=tuple(r.integers(s) for s in p.shape)
            old=p[ix]
            p[ix]=old+1e-5
            a=loss_grad(P,X)[0]
            p[ix]=old-1e-5
            b=loss_grad(P,X)[0]
            p[ix]=old
            assert abs((a-b)/2e-5-g[ix])<1e-7
    print('16 gradient checks passed')

def distances(h,C):
    return ((h[:,None]-C[None])**2).sum(2)**.5

def measure(P,T,episodes,step,seed,world):
    E,U,W,V=P
    a,u=np.where(T>=0)
    labels=T[a,u]
    f=np.tanh(E[a]@W+U[u])
    C=np.stack([f[labels==i].mean(0) for i in range(N)])
    D=distances(C,C)
    ii,jj=np.triu_indices(N,1)
    A,B,M,Q,T2=train_rows(T)
    h2=np.tanh(np.tanh(E[A]@W+U[B])@W+U[Q])
    row=dict(world=world,seed=seed,step=step,one=((f@V).argmax(1)==labels).mean(),two=((h2@V).argmax(1)==T2).mean(),
        rho=spearmanr(jj-ii,D[ii,jj]).statistic)
    for d,(states,moves) in episodes.items():
        truth=states[:,-1]
        for mode in ('free','center','reset'):
            h=E[states[:,0]]
            for i,m in enumerate(moves.T):
                h=np.tanh(h@W+U[m])
                if i+1<d:
                    if mode=='reset':h=E[(h@V).argmax(1)]
                    if mode=='center':h=C[distances(h,C).argmin(1)]
            order=np.argsort(-(h@V),axis=1)
            y=order[:,0]
            row[mode+str(d)]=(y==truth).mean()
            if mode=='free':
                ds=distances(h,C)
                row['nearest'+str(d)]=(ds.argmin(1)==truth).mean()
                ds[np.arange(len(y)),y]=np.inf
                bad=y!=truth
                row['wrong'+str(d)]=int(bad.sum())
                row['retry_output'+str(d)]=int((order[bad,1]==truth[bad]).sum())
                row['retry_center'+str(d)]=int((ds.argmin(1)[bad]==truth[bad]).sum())
    return row,D,C

def train(seed,world,snapshots,examples):
    T=table(world=='scrambled')
    data=train_rows(T)
    episodes={d:paths(T,d) for d in (6,8)}
    P=init(seed)
    m=[np.zeros_like(p) for p in P]
    v=[np.zeros_like(p) for p in P]
    for n in range(STEPS+1):
        if n in SAVES:
            row,D,C=measure(P,T,episodes,n,seed,world)
            if seed==0:
                snapshots[world+str(n)]=(D/D.max()).round(4).tolist()
                examples[world+str(n)]=[p.round(10).tolist() for p in P+[C]]
            yield row
        if n==STEPS:break
        _,G=loss_grad(P,data)
        t=n+1
        for k,(p,g) in enumerate(zip(P,G)):
            m[k]=.9*m[k]+.1*g
            v[k]=.999*v[k]+.001*g*g
            p-=.015*(m[k]/(1-.9**t))/(np.sqrt(v[k]/(1-.999**t))+1e-8)

def main():
    gradient_check()
    snapshots,examples,rows={},{},[]
    for world in ('arithmetic','scrambled'):
        for s in SEEDS:
            rows.extend(train(s,world,snapshots,examples))
            print(world,s, {k:round(float(v),3) for k,v in rows[-1].items() if k!='world'},flush=True)
    with (OUT/'results.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    info=dict(rows=rows,heat=snapshots,models=examples,tables={w:table(w=='scrambled').tolist() for w in ('arithmetic','scrambled')},
              sizes=[len(train_rows(table(w))[0]) for w in (False,True)],np=np.__version__,scipy=scipy.__version__,
              plan=hashlib.sha256((OUT/'PLAN.md').read_bytes()).hexdigest())
    (OUT/'run.json').write_text(json.dumps(info,separators=(',',':')))
if __name__=='__main__':main()
