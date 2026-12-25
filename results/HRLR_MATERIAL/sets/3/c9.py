"""One near text serves g KINDS (same field and method). Its luck is then common to g kinds, so near-random gets its interval over groups; all else over kinds. Also: near only on a part of the kinds."""
from lib import *; t0=time.time()
def sim(seed,R,K,c,W,g=1,part=1.,A=4):
    rng=np.random.default_rng(seed); K=K//g*g; cn=np.zeros(4); D,T=W['D'],W['T']; b=max(1,int(4e6/(K*8))); done=0
    while done<R:
        r=min(b,R-done); z=rng.standard_normal((r,K,9)); h=ndtri(np.clip(.45+L(c)+dev('all',.1,z),.004,.996)); u=rng.standard_normal((r,K,8)); u[...,NE]=np.repeat(rng.standard_normal((r,K//g)),g,1)
        p=ndtr((h+D**.5*rng.standard_normal((r,K,1))+T**.5*u)/(1-D-T)**.5); Y=sum(rng.random(p.shape)<p for _ in range(A))/A
        m=Y.mean(1); X=Y-m[:,None]; V=np.einsum('rka,rkb->rab',X,X)/(K-1); v=rule(np.where(np.arange(8)==NE,m+9,m),V,K)      # near made certain here, judged below
        d=(Y[...,NE]-Y[...,ra])[:,:int(K*part)//g*g].reshape(r,-1,g).mean(2); n=d.shape[1]; ok=d.mean(1)-T_.ppf(.975,n-1)*d.std(1,ddof=1)/n**.5>0
        v[(v==2)&~ok]=3; cn+=np.bincount(v,minlength=4); done+=r
    return cn/R
print('stop chance (4000 runs) by g = kinds per near text, and with near on half / a third of the kinds')
for n,w,Ks in(('world 1',W1,(310,440)),('old split',WO,(389,549))):
    for c,l,K in(('E','near +10',Ks[0]),((0,0,0,0,0,0,0,7),'near +7',Ks[0]),('F','near +5',Ks[1])):
        print(n,l,'K',K,{f'g{g}':round(float(sim(5,4000,K,c,w,g)[2]),3) for g in(1,2,4,8)},'half %.3f third %.3f'%(sim(6,4000,K,c,w,1,.5)[2],sim(7,4000,K,c,w,1,1/3)[2]),f'[{time.time()-t0:.0f}s]',flush=True)
