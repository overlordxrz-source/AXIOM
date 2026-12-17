import numpy as np, itertools, time
n=15; Z=((np.arange(2**n)[:,None]>>np.arange(n))&1).astype(np.int8)
P=2**np.arange(n)
def f(cell,o):
    b=[np.roll(Z,-k,1) for k in (0,)+tuple(o)]
    if cell=='1,1': return b[0]
    if cell=='3,1': return b[0]^(b[1]&b[2])
    if cell=='5,1': return b[0]^((b[1]^b[2])&(b[3]^b[4]))
    if cell=='3,3': return b[0]^b[1]^b[2]
    if cell=='5,3': return b[0]^b[1]^b[2]^(b[3]&b[4])
    if cell=='5,5': return b[0]^b[1]^b[2]^b[3]^b[4]
rng=np.random.default_rng(0)
for c,m in (('1,1',0),('3,1',2),('5,1',4),('3,3',2),('5,3',4),('5,5',4)):
    ok=[];tot=0
    opts=list(itertools.permutations(range(1,n),m)); 
    if len(opts)>600: opts=[opts[i] for i in rng.choice(len(opts),600,replace=False)]
    for o in opts:
        tot+=1
        y=f(c,o)@P
        if len(np.unique(y))==2**n: ok.append(o)
    # fourier of output bit 0
    info=''
    if ok:
        y=1-2*f(c,ok[0])[:,0].astype(float); a=y.copy(); h=1
        while h<2**n:
            a=a.reshape(-1,2,h); a=np.stack([a[:,0]+a[:,1],a[:,0]-a[:,1]],1).reshape(-1); h*=2
        a/=2**n; nz=np.nonzero(abs(a)>1e-9)[0]; info=sorted((bin(i).count('1'),round(float(a[i]),3)) for i in nz)
    print(c,'valid',len(ok),'/',tot,ok[:4],info,flush=True)
