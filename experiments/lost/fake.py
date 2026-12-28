import numpy as np, json, sys
r=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); knows=float(sys.argv[3]); out=open(sys.argv[4],'w')
for kind in ('a','b','c'):
    for i in range(N):
        y=int(r.integers(1,10)); base=r.normal(size=10); e=np.eye(10)[y]
        ev=e*1.6+base*1.0                   # what the machine works out late
        z1=2*(e*.8+r.normal(size=10)); z2=1.4*(1.6*ev+.4*z1)
        if knows and r.random()<knows: z1=z1+6*e
        z1,z2=[z-np.log(np.exp(z).sum()) for z in (z1,z2)]
        out.write(json.dumps(dict(kind=kind,seed=i,y=y,k=1,s=[int(r.integers(1,10))],g=str(i),z1=[round(float(x),4) for x in z1],z2=[round(float(x),4) for x in z2]))+'\n')
