"""Independent solver. Method: compute ALL homs from the presented group to Z/48 (kernel of relation matrix by diagonalising over Z/48
with integer Euclid steps). By duality, x*y=z is forced iff every hom agrees. Nothing imported from experiments/."""
import numpy as np, time, sys
from math import gcd
M=48; GC=np.array([gcd(i,M) for i in range(M)]); GC[0]=M
def homs(R):
    R=np.unique(R%M,axis=0).astype(np.int64); n=R.shape[1]; V=np.eye(n,dtype=np.int64); d=np.zeros(n,dtype=np.int64); t=0
    while t<min(R.shape):
        sub=GC[R[t:,t:]]; i,j=np.unravel_index(sub.argmin(),sub.shape)
        if sub[i,j]==M: break
        i+=t;j+=t; R[[t,i]]=R[[i,t]]; R[:,[t,j]]=R[:,[j,t]]; V[:,[t,j]]=V[:,[j,t]]
        while True:
            g=int(GC[R[t,t]]); u=next(u for u in range(M) if gcd(u,M)==1 and u*int(R[t,t])%M==g); R[t]=R[t]*u%M
            q=R[:,t]//g; q[t]=0; R=(R-q[:,None]*R[t])%M
            b=np.nonzero(R[:,t])[0]; b=b[b!=t]
            if len(b): R[[t,b[0]]]=R[[b[0],t]]; continue      # strictly smaller remainder: Euclid
            q=R[t]//g; q[t]=0; R=(R-R[:,[t]]*q)%M; V=(V-V[:,[t]]*q)%M
            b=np.nonzero(R[t])[0]; b=b[b!=t]
            if len(b): j=b[0]; R[:,[t,j]]=R[:,[j,t]]; V[:,[t,j]]=V[:,[j,t]]; continue
            d[t]=R[t,t]; break
        t+=1
    mult=np.array([M//gcd(int(x),M)%M if x else 1 for x in d]); K=V*mult%M
    return K[:,K.any(0)]
def solve(T,idx,iso=False):
    n=len(T);x,y=idx//n,idx%n;z=T.ravel()[idx];k=3*n if iso else n;a,b,c=(0,n,2*n) if iso else (0,0,0)
    R=np.zeros((len(idx),k),int);r=np.arange(len(idx));np.add.at(R,(r,a+x),1);np.add.at(R,(r,b+y),1);np.add.at(R,(r,c+z),-1)
    K=homs(R); assert not ((R@K)%M).any()
    ref=any(len({tuple(v) for v in K[o:o+n]})<n for o in {a,b,c})
    if ref: return True,np.full(n*n,-1)
    look={tuple(v):i for i,v in enumerate(K[c:c+n])}
    S=(K[a:a+n][:,None]+K[b:b+n][None])%M
    return False,np.array([look.get(tuple(v),-1) for v in S.reshape(n*n,-1)])
I,J=np.mgrid[:48,:48]
def base(name,rng):
    Z=(I+J)%48
    if name=='Z48':return Z
    if name=='Z2xZ24':return ((I//24+J//24)%2)*24+(I+J)%24
    if name=='Z4xZ12':return ((I//12+J//12)%4)*12+(I%12+J%12)%12
    if name=='D24':
        return np.where(I//24==0,(I%24+J%24)%24,(I%24-J%24)%24)+24*((I//24+J//24)%2)
    if name=='comm': p=rng.permutation(48);return rng.permutation(48)[Z[p][:,p]]
    if name=='iso': return rng.permutation(48)[Z[rng.permutation(48)][:,rng.permutation(48)]]
    k=int(name[4:]);T=Z.copy()
    for c in rng.choice(576,k,replace=False):
        a,b=divmod(int(c),24)
        for x in(a,a+24):
            for y in(b,b+24):T[x,y]=(T[x,y]+24)%48
    assert (T!=Z).sum()==4*k
    return T
def rel(T,rng):
    p=rng.permutation(48);B=np.empty_like(T);B[p[:,None],p[None]]=p[T];return B
def cell(name,m,trials,iso=False,seed=0):
    ref=comp=wrong=0;acc=[];nc=na=0
    for t in range(trials):
        rng=np.random.default_rng([987001,seed,t,m,sum(map(ord,name))]);T=rel(base(name,rng),rng);idx=rng.choice(2304,m,replace=False)
        r,p=solve(T,idx,iso);h=np.ones(2304,bool);h[idx]=False;v=T.ravel();ref+=r;wrong+=int(((p>=0)&(p!=v)&h).sum())
        if h.any(): a=(p==v)[h].mean();acc.append(a);comp+=a>=.95
        else: acc.append((p==v).mean());comp+=acc[-1]==1
        O={int(i):int(v[i]) for i in idx}
        nc+=any(O.get((i%48)*48+i//48,o)!=o for i,o in O.items())
        bad=False
        for i,o in O.items():
            a,b=divmod(i,48)
            for c in range(48):
                l=O.get(o*48+c);bc=O.get(b*48+c)
                if l is None or bc is None: continue
                rr=O.get(a*48+bc)
                if rr is not None and rr!=l: bad=True;break
            if bad:break
        na+=bad
    print(name,m,'ISO' if iso else 'GRP','trials',trials,'refuted',ref,'complete',comp,'mean %.4f'%np.mean(acc),'wrong',wrong,'noncomm',nc,'nonassoc',na,flush=True)
if __name__=='__main__':
    t0=time.process_time();A=['Z48','Z2xZ24','Z4xZ12']
    for n in A: cell(n,2304,2);cell(n,2304,1,True)
    for m in(60,80,100,120,160,230):
        for n in A: cell(n,m,100)
    for n in('D24','comm','iso','near1','near48'): cell(n,40,50);cell(n,120,50);cell(n,230,100)
    cell('near1',691,100)
    for n in A+['comm','iso','D24']: cell(n,230,15,True); cell(n,460,30,True)
    print('cpu',time.process_time()-t0)
