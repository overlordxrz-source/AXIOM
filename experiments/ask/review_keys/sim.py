# own simulation. Bills averaged exactly over the first yes and over ties. python sim.py LIVES SEED
import sys, numpy as np
from lang import *
D,B=12,12; S,_=build(); L={5:pool(S,5),7:pool(S,7)}
R=np.arange(B); PR=.5**(R+1)
def bill(q1,q2,k):
    w=np.log2(np.maximum(np.outer(q1,q2).ravel(),1e-250)); d=w-w[k[0]*P+k[1]]   # d_j: s asked before r iff d_j-s > -r
    d=np.delete(d,k[0]*P+k[1])[:,None]+R[None]                                      # number of s in 0..11 with s<d ; tie (s==d) half
    e=np.round(d); near=np.abs(d-e)<1e-6
    c=np.where(near,np.clip(e,0,B)+.5*((e>=0)&(e<B)),np.clip(np.ceil(d),0,B))
    rank=c.sum(0)+R+1
    rest=np.where(B-R-1==0,1,B-R-1+.5)
    return float((PR*(rank+rest)).sum()/PR.sum())                                    # all-zero object left out (1 in 4096)
def rules(kind,g):
    a=g.integers(1,P,2); b=g.integers(0,P,2); e={'line':1,'square':2,'cube':3}.get(kind)
    if kind=='constant': return lambda u:(int(b[0]),int(b[1]))
    if e: return lambda u:tuple(int((a[i]*int(u[i])**e+b[i])%P) for i in (0,1))
    return lambda u:tuple(int(x) for x in g.integers(0,P,2))
one=np.full(P,1/P)
def crp(ks,rate):              # name-blind, learned repeat rate: rate over a grid, posterior from the keys seen
    n=np.bincount(ks,minlength=P) if ks else np.zeros(P,int)
    out=np.zeros(P); tot=0
    grid=[0,.02,.05,.1,.2,.4,.7,.95]                                                # chance that the next key is a repeat of an old one
    for t in grid:
        l=1.; seen=[]
        for k in ks:
            if seen: l*= t*seen.count(k)/len(seen) if k in seen else (1-t)/(P-len(set(seen)))
            else: l*=1/P
            seen.append(k)
        if not ks: v=one
        else:
            m=len(set(ks)); v=np.where(n>0,t*n/len(ks),(1-t)/(P-m))
        out+=l*v; tot+=l
    return out/tot
def analogy(us,ks,u,modp=True):   # parallelogram votes: u=ui+uj-ul -> ki+kj-kl ; one step, stored cases only
    v=np.zeros(P); n=len(us)
    for i in range(n):
        for j in range(i,n):
            for l in range(n):
                if l!=i and l!=j and (us[i]+us[j]-us[l]-u)%P==0: v[(ks[i]+ks[j]-ks[l])%P]+=1
    return v
def ana_arm(us,ks,u,mode):
    # trust in the analogy learned from leave-one-out hits among stored cases; fallback = learned repeat rate
    base=crp(ks,None); v=analogy(us,ks,u)
    if v.sum()==0: return base
    h=m=0
    for t in range(1,len(us)):
        x=analogy(us[:t],ks[:t],us[t])
        if x.sum():
            if x[ks[t]]==x.max(): h+=1
            else: m+=1
    tr=(h+1)/(h+m+2) if mode=='learn' else .5
    return (1-tr)*base+tr*v/v.sum()
ARMS=['nev+ana','fresh','same','never','repeat','analogy','analogy.5','rule5','rule7','toldclass']
def life(kind,g):
    f=rules(kind,g); U=np.stack([g.permutation(P)[:D] for _ in (0,1)],1); out=np.zeros((len(ARMS),D)); us=[[],[]]; ks=[[],[]]
    post={t:[[L[t][1]*.5,.5] for _ in (0,1)] for t in L}
    e={'line':1,'square':2,'cube':3}.get(kind); T=None
    if e: A=np.repeat(np.arange(1,P),P); BB=np.tile(np.arange(P),P-1); T=[np.ones(len(A)) for _ in (0,1)]
    for d in range(D):
        u=[int(x) for x in U[d]]; k=f(u); H={}
        H['fresh']=[one,one]
        H['same']=[.5*one+.5*np.bincount(ks[i],minlength=P)/d for i in (0,1)] if d else [one,one]
        H['never']=[np.where(np.bincount(ks[i],minlength=P)>0,1e-3,1.) for i in (0,1)] if d else [one,one]
        va=[analogy(us[i],ks[i],u[i]) for i in (0,1)]; H['nev+ana']=[(H['never'][i]/H['never'][i].sum()+9*va[i]/va[i].sum())/10 if va[i].sum() else H['never'][i] for i in (0,1)]
        H['repeat']=[crp(ks[i],None) for i in (0,1)]
        H['analogy']=[ana_arm(us[i],ks[i],u[i],'learn') for i in (0,1)]
        H['analogy.5']=[ana_arm(us[i],ks[i],u[i],'half') for i in (0,1)]
        for t in L: H[f'rule{t}']=[np.bincount(L[t][0][:,u[i]],post[t][i][0],P)+post[t][i][1]*one for i in (0,1)]
        H['toldclass']=[np.bincount((A*u[i]**e+BB)%P,T[i],P)+1e-12 for i in (0,1)] if e else H['fresh']
        for j,a in enumerate(ARMS): out[j,d]=bill(*(x/x.sum() for x in H[a]),k)
        for i in (0,1):
            us[i].append(u[i]); ks[i].append(k[i])
            for t in L: post[t][i][0]=post[t][i][0]*(L[t][0][:,u[i]]==k[i]); post[t][i][1]/=P
            if e: T[i]=T[i]*((A*u[i]**e+BB)%P==k[i])
    return out
if __name__=='__main__':
    n,s=int(sys.argv[1]),int(sys.argv[2])
    for q,kind in enumerate(('constant','line','square','cube','re-dealt')):
        X=np.array([life(kind,np.random.default_rng([s,q,i,77])) for i in range(n)]); T=X.sum(2)
        for j,a in enumerate(ARMS): print(kind,a,n,f'{T[:,j].mean():.0f} +-{1.96*T[:,j].std(ddof=1)/n**.5:.0f}','|',*(f'{x:.0f}' for x in X[:,j].mean(0)),flush=True)
