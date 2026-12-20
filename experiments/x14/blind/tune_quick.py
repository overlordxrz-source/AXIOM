import sys,time; sys.path.insert(0,'/Users/overlord/Projects/AXIOM/experiments/x14/blind')
n=int(sys.argv[1]); base=int(sys.argv[2]); only=sys.argv[3].split(',') if len(sys.argv)>3 else None
sys.argv=['x','1',str(base)]
import numpy as np, blind, check_blind as c
lam=10.0**np.arange(-4,3.1,.5)
for k,mk in blind.FAMILIES.items():
    if only and k not in only: continue
    t=time.time(); U=[];T=[];T2=[];R1=[];R2=[];C=[]
    for i in range(n):
        f=mk(np.random.default_rng(base+i)); g=np.random.default_rng([base+i,5])
        for pop,(d,TT,RR) in enumerate(((c.draw,T,R1),(c.lopsided,T2,R2))):
            X,Y=d(g,8000),d(g,1000); A,B=f(X),f(Y); mu,s=A.mean(0),A.std(0)+1e-12; A=(A-mu)/s;B=(B-mu)/s
            TT.append(c.twins(f,X,A,mu,s,Y[:60]))
            RR.append(c.r2(Y,c.local_linear(c.cKDTree(A),A,X,B)[0]).min())
            if pop==0: U.append(1-np.mean([c.affine(A[j:j+16],X[j:j+16],B,Y,lam).mean() for j in range(0,128,16)]))
            C.append(s.min()/np.median(s))
    print(f"{k:14s} unexpl med {np.median(U):.3f} >=.02 in {np.mean(np.array(U)>=.02):.0%} [{min(U):.3f},{max(U):.3f}] R1 {min(R1):.4f}/{min(R2):.4f} twin {min(T):.3f}/{min(T2):.3f} (med {np.median(T):.3f}) sdmin {min(C):.3f} var {c.variety(mk)[0]:.2f} ms {c.speed(mk):.2f} [{(time.time()-t)/n:.1f}s/inst]",flush=True)
