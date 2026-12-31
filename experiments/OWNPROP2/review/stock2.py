import sys; sys.path.insert(0,'code'); import numpy as np, t2
from play import play, pairs
def soft(c):  # single known thing that tells most, but counts shrunk toward the plain share with weight c
    def f(EX,st):
        P=np.zeros(st.shape)
        for b in range(len(st)):
            E=EX[b]; k=np.where(st[b]<2)[0]; base=(E.sum(0)+.5)/17; l0=np.log(base/(1-base)); best=base.copy()
            for i in k:
                m=E[:,i]==st[b,i]; q=(E[m].sum(0)+c*base)/(m.sum()+c); best=np.where(np.abs(q-.5)>np.abs(best-.5),q,best)
            P[b]=best
        return P
    return f
def bayes(c):  # naive sum of log ratios of all known things, shrunk
    def f(EX,st):
        P=np.zeros(st.shape)
        for b in range(len(st)):
            E=EX[b].astype(float); k=np.where(st[b]<2)[0]; base=(E.sum(0)+.5)/17; l=np.log(base/(1-base))
            for i in k:
                a=(E[:,i]==st[b,i]).astype(float); y=a@E; n=a@(1-E); s=a.mean(); y=(y+c*s)/(E.sum(0)+c); n=(n+c*s)/((1-E).sum(0)+c); l=l+np.log((y+1e-9)/(n+1e-9))
            P[b]=1/(1+np.exp(-l))
        return P
    return f
for i,n,EX,Y,L in t2.problems():
    if i<2: print(f"{n:8} pairs {play(pairs,EX,Y)[0].mean():.2f} "+" ".join(f"soft{c} {play(soft(c),EX,Y)[0].mean():.2f}" for c in(1,2,4))+" "+" ".join(f"bayes{c} {play(bayes(c),EX,Y)[0].mean():.2f}" for c in(1,2,4)),flush=True)
