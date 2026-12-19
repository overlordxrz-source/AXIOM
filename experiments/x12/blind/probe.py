import sys; sys.path.insert(0,'/Users/overlord/Projects/AXIOM/experiments/x12/blind')
import numpy as np, blind, check_blind as c
lams=10.0**np.arange(-4,3.1,.5)
N=int(sys.argv[1])
for fam in sys.argv[2].split(','):
    o=[];h=[]
    for i in range(N):
        f=blind.FAMILIES[fam](np.random.default_rng(20000+i)); rng=np.random.default_rng([20000+i,77])
        X,Y=c.draw(rng,4000),c.draw(rng,1000); A=f(X); mu,s=A.mean(0),A.std(0)
        B=(f(Y)-mu)/s; A=(A-mu)/s
        o.append(c.twins(f,X,A,mu,s,Y[:60]))
        h.append(1-np.mean([c.affine(A[j:j+16],X[j:j+16],B,Y,lams).mean() for j in range(0,128,16)]))
    h=np.array(h)
    print(fam,np.round(sorted(o)[:8],3),'frac twin<.02',np.mean(np.array(o)<.02),'| aff unexpl med',round(np.median(h),3),'frac>=.02',np.mean(h>=.02), 'ms',round(c.speed(blind.FAMILIES[fam]),2),flush=True)
