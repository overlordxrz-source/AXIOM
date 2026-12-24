# ask-by-ask, no rank formula; true all-zero handling; also: was the winning question asked before on an earlier object?
import sys, numpy as np
from lang import *
D,B=12,12; S,_=build(); F,p0=pool(S,5)
def life(arm,g,kind):
    a=g.integers(1,P,2); b=g.integers(0,P,2); U=np.stack([g.permutation(P)[:D] for _ in (0,1)],1); post=[p0*.5,p0*.5]; z=[.5,.5]; seen=[[],[]]; asked=np.zeros((P*P,B),bool); tot=0; rep=[]; per=[]; keyb=[]
    for d in range(D):
        u=U[d]; k=[int((a[i]*u[i]+b[i])%P) for i in (0,1)] if kind=='line' else [int(x) for x in g.integers(0,P,2)]
        bits=g.integers(0,2,B); q=[]
        for i in (0,1):
            if arm=='rule5': v=np.bincount(F[:,u[i]],post[i],P)+z[i]/P
            elif arm=='never' and d: v=np.ones(P); v[seen[i]]=1e-3
            else: v=np.ones(P)
            q.append(v/v.sum())
        w=np.outer(*q).ravel()*(1+1e-9*g.random(P*P)); w/=w.sum(); w=w/2; pos=np.zeros(P*P,int); K=k[0]*P+k[1]; n=0; zero=False; now=[]
        while True:
            j=int(w.argmax())
            if not zero and w[j]<2.**-B:                         # proposing 'all zeros' is now the likeliest success
                n+=1; zero=True
                if not bits.any(): learned=False; break
                continue
            s=pos[j]; n+=1; now.append((j,s))
            if j==K and bits[s]:
                left=B-s-1
                n+= 1 if left==0 else left-1+int(g.integers(1,3)); learned=True; rep.append(asked[j,s]); keyb.append(asked[j].any()); break
            pos[j]+=1; w[j]= w[j]/2 if pos[j]<B else 0
        for j,s in now: asked[j,s]=True
        tot+=n; per.append(n)
        if learned:
            for i in (0,1): post[i]=post[i]*(F[:,u[i]]==k[i]); z[i]/=P; seen[i].append(k[i])
        else: rep.append(False); keyb.append(False)
    return per,rep,keyb
n=int(sys.argv[1])
for kind in ('line','re-dealt'):
    for arm in ('fresh','never','rule5'):
        R=[life(arm,np.random.default_rng([5,i,3]),kind) for i in range(n)]; X=np.array([r[0] for r in R]); T=X.sum(1)
        print(kind,arm,n,f'{T.mean():.0f} +-{1.96*T.std(ddof=1)/n**.5:.0f}','| winning (key,position) already asked on an earlier object, by domain:',*np.array([r[1] for r in R]).mean(0).round(2),'| key asked before:',*np.array([r[2] for r in R]).mean(0).round(2),flush=True)
