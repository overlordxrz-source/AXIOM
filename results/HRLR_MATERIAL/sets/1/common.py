import numpy as np, time
from scipy.special import ndtri, ndtr
from scipy.stats import t as tdist
ARMS=['nothing','random','false','far','package','unpaired','dictionary','near']
N,RA,FA,FAR,PK,UN,DI,NE=range(8)
CASES={'A':(7,3,0,3,10),'B':(7,3,3,3,10),'C':(5,2,2,2,10),'D':(10,5,5,5,10),'E':(0,0,0,0,10),'F':(0,0,0,0,5)}
WANT={'A':'pass','B':'pass','C':'pass','D':'pass','E':'stop','F':'stop'}
VERD=['pass','open','stop','undecided']
def leads(case):
    p,f,u,d,n=CASES[case] if isinstance(case,str) else case
    return np.array([0,0,0,f,p,u,d,n],float)/100
# contrasts: 0-2 package-(n,r,f); 3-5 far-; 6-8 dict-; 9 package-unpaired; 10 near-random
CON=[(PK,N),(PK,RA),(PK,FA),(FAR,N),(FAR,RA),(FAR,FA),(DI,N),(DI,RA),(DI,FA),(PK,UN),(NE,RA)]
CI=np.array([c[0] for c in CON]); CJ=np.array([c[1] for c in CON])
def effcov(kind='base',spread=10.):
    """covariance (points^2/1e4) of kind effects of the 8 arms"""
    s=spread/100
    if kind=='base': return np.eye(8)*s*s/2
    if kind.startswith('rho'):            # leads over nothing: SD=spread, correlation rho
        r=float(kind[3:]); C=s*s*(r*np.ones((8,8))+(1-r)*np.eye(8)); C[0,:]=0; C[:,0]=0; return C
    if kind=='related':                   # 5 relative-type arms share most of their effect; lead over controls SD=spread, among each other .447*spread
        C=np.zeros((8,8)); C[3:,3:]=.4*s*s; C+=np.diag([.5]*3+[.1]*5)*s*s; return C
    raise ValueError(kind)
def verdict(mean,lo,up,m0):
    """lo,up: (...,11); m0: (...,3) means of nothing, random, false. returns 0 pass 1 open 2 stop 3 undecided"""
    beats=lo>0
    pk3=beats[...,0:3].all(-1); fa3=beats[...,3:6].all(-1)
    ps=fa3|(pk3&beats[...,9]); op=pk3&~ps
    b=m0.argmax(-1)
    below=np.ones(b.shape,bool)
    for off in (0,3,6):
        L=np.take_along_axis(lo[...,off:off+3],b[...,None],-1)[...,0]; U=np.take_along_axis(up[...,off:off+3],b[...,None],-1)[...,0]
        below&=(L<=0)&(U<.05)
    st=~ps&~op&beats[...,10]&below
    return np.where(ps,0,np.where(op,1,np.where(st,2,3))),beats
def grid(Kmax):
    g=[k for k in range(5,min(Kmax,60)+1)]; k=60
    while k<Kmax: k=max(k+1,int(k*1.015)); g.append(min(k,Kmax))
    return np.array(sorted(set(g)))
def simbin(cases,n,m,Ks,R,seed,D=.6,T=.1,cov=None,basesd=0.,batch=None,ret_means=False,skew=False):
    """right/wrong simulation. Returns {case: verdict fractions (len(Ks),4)}, and beat rates of 11 contrasts"""
    if cov is None: cov=effcov()
    Ks=np.asarray(Ks); Kmax=int(Ks.max()); rng=np.random.default_rng(seed)
    w,V=np.linalg.eigh(cov); A=(V*np.sqrt(np.clip(w,0,None))).astype('f4')
    if batch is None: batch=max(1,int(1.2e7/(Kmax*n*8)))
    tc=tdist.ppf(.975,Ks-1)[None,:,None]
    cnt={c:np.zeros((len(Ks),4)) for c in cases}; bt={c:np.zeros((len(Ks),11)) for c in cases}; done=0; mm={c:[] for c in cases}
    starts=np.r_[0,Ks[:-1]]
    sD,sT,sE=np.float32(D**.5),np.float32(T**.5),np.float32(max(1-D-T,0)**.5)
    while done<R:
        r=min(batch,R-done)
        z=rng.standard_normal((r,Kmax,8),dtype='f4')
        if skew: z=np.where(rng.random((r,Kmax,8))<.2,2.,-.5).astype('f4')   # two-point: 1 kind in 5 far above, rest slightly below; mean 0 var 1
        e=z@A.T
        if basesd: e=e+np.float32(basesd)*rng.standard_normal((r,Kmax,1),dtype='f4')
        lat=sD*rng.standard_normal((r,Kmax,n,1),dtype='f4')
        if T>0: lat=lat+sT*rng.standard_normal((r,Kmax,n,8),dtype='f4')
        else: lat=np.broadcast_to(lat,(r,Kmax,n,8))
        thr={c:-ndtri(np.clip(.45+leads(c).astype('f4')+e,.005,.995)).astype('f4')[:,:,None,:] for c in cases}
        S={c:np.zeros((r,Kmax,8),'f4') for c in cases}
        for j in range(m):
            y=lat+sE*rng.standard_normal((r,Kmax,n,8),dtype='f4')
            for c in cases: S[c]+=(y>thr[c]).sum(2)
        for c in cases:
            M=S[c].astype('f8')/(n*m)
            if ret_means: mm[c].append(M)
            d=M[...,CI]-M[...,CJ]
            s1=np.add.reduceat(d,starts,1).cumsum(1); s2=np.add.reduceat(d*d,starts,1).cumsum(1); s0=np.add.reduceat(M[...,:3],starts,1).cumsum(1)
            k=Ks[None,:,None]; mu=s1/k; v=np.clip(s2/k-mu*mu,0,None)*k/(k-1); h=tc*np.sqrt(v/k)
            vd,b=verdict(mu,mu-h,mu+h,s0/k)
            for q in range(4): cnt[c][:,q]+=(vd==q).sum(0)
            bt[c]+=b.sum(0)
        done+=r
    out={c:cnt[c]/R for c in cases},{c:bt[c]/R for c in cases}
    return (*out,{c:np.concatenate(mm[c]) for c in cases}) if ret_means else out
def cross(Ks,P,target=.8):
    """smooth crossing of 80%: probit(P) quadratic in log K near the crossing"""
    Ks=np.asarray(Ks,float); P=np.asarray(P)
    if P.max()<target: return np.inf
    i=np.argmax(P>=target); k0=Ks[i]
    s=(Ks>k0/1.45)&(Ks<k0*1.45)&(P>.02)&(P<.999)
    if s.sum()<4: return float(k0)
    x=np.log(Ks[s]/k0); c=np.polyfit(x,ndtri(P[s]),2 if s.sum()>6 else 1); xx=np.linspace(x[0],x[-1],4001); f=np.polyval(c,xx)-ndtri(target)
    j=np.argmax(f>=0); return float(k0*np.exp(xx[j])) if f.max()>=0 else float(k0)
# ---------- second method: covariance by quadrature, bell-curve kind means, Bartlett draws ----------
_gx,_gw=np.polynomial.hermite_e.hermegauss(80); _gw=_gw/_gw.sum()
_hx,_hw=np.polynomial.hermite_e.hermegauss(9); _hw=_hw/_hw.sum()
def kindcov(case,n,m,D=.6,T=.1,cov=None):
    """exact mean and covariance of one kind's 8 arm means"""
    if cov is None: cov=effcov()
    q=.45+leads(case); S=np.zeros((8,8)); sD=D**.5
    def g(qv,extra): # P(right | b), extra = variance not from b
        return ndtr((ndtri(np.clip(qv,.005,.995))[...,None]+sD*_gx)/np.sqrt(extra))
    for a in range(8):
        for b in range(a,8):
            if a==b:
                sa=cov[a,a]**.5; qa=q[a]+sa*_hx
                p=np.clip(qa,.005,.995); EY=(_hw*p).sum(); vk=(_hw*p*p).sum()-EY**2
                # same problem two draws: latent correlation D+T
                s2=(D+T)**.5; gg=ndtr((ndtri(p)[:,None]+s2*_gx)/np.sqrt(max(1-D-T,1e-9))); two=(_hw*((gg**2)@_gw)).sum()
                same=EY; e2=(_hw*p*p).sum()
                S[a,a]=vk+((same/m+two*(1-1/m))-e2)/n
            else:
                c2=cov[np.ix_([a,b],[a,b])]; w,V=np.linalg.eigh(c2); L=V*np.sqrt(np.clip(w,0,None))
                X,Y=np.meshgrid(_hx,_hx,indexing='ij'); W=np.outer(_hw,_hw)
                qa=q[a]+L[0,0]*X+L[0,1]*Y; qb=q[b]+L[1,0]*X+L[1,1]*Y
                pa,pb=np.clip(qa,.005,.995),np.clip(qb,.005,.995)
                j=((g(pa,1-D)*g(pb,1-D))@_gw); epp=(W*pa*pb).sum(); ea=(W*pa).sum(); eb=(W*pb).sum()
                S[a,b]=S[b,a]=epp-ea*eb+((W*j).sum()-epp)/n
    return q,S
def simnorm(q,S,K,R,rng):
    L=np.linalg.cholesky(S+1e-12*np.eye(8)); mean=q+(rng.standard_normal((R,8))@L.T)/K**.5
    # sample covariance by Bartlett
    A=np.tril(rng.standard_normal((R,8,8)),-1); idx=np.arange(8); A[:,idx,idx]=np.sqrt(rng.chisquare(np.maximum(K-1-idx,1),(R,8)))
    B=L@A; diff=B[:,CI,:]-B[:,CJ,:]; v=(diff**2).sum(-1)/(K-1); h=tdist.ppf(.975,K-1)*np.sqrt(v/K); mu=mean[:,CI]-mean[:,CJ]
    vd,b=verdict(mu,mu-h,mu+h,mean[:,:3]); return np.bincount(vd,minlength=4)/R,b.mean(0)
def Knorm(case,n,m,R=8000,seed=1,Kcap=20000,want=None,**kw):
    q,S=kindcov(case,n,m,**kw); w=VERD.index(want or WANT[case])
    P=lambda K,s: simnorm(q,S,K,R,np.random.default_rng([seed,s,K]))[0][w]
    lo,hi=10,Kcap
    if P(hi,0)<.8: return np.inf
    while hi/lo>1.15:
        mid=int((lo*hi)**.5)
        if P(mid,0)>=.8: hi=mid
        else: lo=mid
    c=(lo*hi)**.5; ks=np.unique(np.maximum(9,np.round(c*np.exp(np.linspace(-.35,.35,15))).astype(int))); ps=np.array([P(int(k),1) for k in ks])
    ps=np.clip(ps,1e-3,1-1e-3); co=np.polyfit(np.log(ks/c),ndtri(ps),2); xx=np.linspace(-.35,.35,2001); f=np.polyval(co,xx)-ndtri(.8)
    return float(c*np.exp(xx[np.argmax(f>=0)])) if f.max()>=0 else np.inf
