"""Right/wrong simulation + normal-theory second method. Arms: 0 nothing 1 random 2 false 3 far 4 package 5 unpaired 6 dictionary 7 near
MODEL. Kind k, arm a: true share solved m = .45 + lead_a + u_k + dev_ka (points scale; u_k = kind difficulty, sd SU;
dev_ka has covariance CD; base CD = 50*I points^2 so EVERY pair of arms differs from kind to kind with sd 10).
Problem p: answer right iff  sqrt(rs)*D_p + sqrt(rt)*T_pa + sqrt(1-rs-rt)*E_par < Phi^-1(m)   (all standard normal).
D = difficulty, the same in all arms; T = how the text suits this one problem; E = luck of the draw, new for each answer.
The average over problems is exactly m, so leads and spread are in points without conversion."""
import numpy as np
from scipy.special import ndtri, ndtr
from scipy import stats
N,R_,F,FAR,PK,UN,DI,NE=range(8)
CASES={'A':(7,3,0,3,10),'B':(7,3,3,3,10),'C':(5,2,2,2,10),'D':(10,5,5,5,10),'E':(0,0,0,0,10),'F':(0,0,0,0,5)}
WANT={c:('pass' if c in 'ABCD' else 'stop') for c in CASES}
V=['pass','open','stop','undecided']
def leads(c):
    p,f,u,d,n=CASES[c] if isinstance(c,str) else c
    return np.array([0,0,0,f,p,u,d,n],float)/100
def cov_dev(kind='base',tau=10.,rho=0.):
    t=(tau/100)**2; C=np.eye(8)*t/2
    if kind=='together':      # five text arms share rho*t; own part (1-rho)t/2: text-control sd tau, text-text tau*sqrt(1-rho)
        C=np.eye(8)*(1-rho)*t/2; C[3:,3:]+=rho*t
    if kind=='overnothing':   # leads over nothing independent, sd tau each: other pairs 1.41 tau
        C=np.eye(8)*t; C[0,0]=0
    return C
BASE=dict(rs=.7,rt=.1,su=.10,kind='base',tau=10.,rho=0.)
PAIRS=[(PK,N),(PK,R_),(PK,F),(FAR,N),(FAR,R_),(FAR,F),(DI,N),(DI,R_),(DI,F),(PK,UN),(NE,R_)]
I=np.array([p[0] for p in PAIRS]); J=np.array([p[1] for p in PAIRS])
def root(C):
    w,v=np.linalg.eigh(C); return (v*np.sqrt(np.clip(w,0,None))).astype(np.float32)
def true_m(rng,n,c,par):
    A=root(cov_dev(par['kind'],par['tau'],par['rho']))
    m=.45+leads(c).astype(np.float32)+rng.standard_normal((n,8),dtype=np.float32)@A.T
    m+=par['su']*rng.standard_normal((n,1),dtype=np.float32)
    return np.clip(m,.01,.99)
def kinds(rng,n,P,R,c,par):
    q=ndtri(true_m(rng,n,c,par)).astype(np.float32)
    rs,rt=par['rs'],par['rt']; re=1-rs-rt
    thr=q[:,None,:]-np.float32(rs**.5)*rng.standard_normal((n,P,1),dtype=np.float32)
    if rt>0: thr=thr-np.float32(rt**.5)*rng.standard_normal((n,P,8),dtype=np.float32)
    y=np.zeros((n,8),np.float32)
    for _ in range(R): y+=(np.float32(re**.5)*rng.standard_normal((n,P,8),dtype=np.float32)<thr).sum(1)
    return y/(P*R)
def judge(M,S2,Kv,best):
    """M,S2: (...,11) mean and variance of the 11 differences; Kv: kinds; best (...) index 0..2 of best control. -> verdict code"""
    h=stats.t.ppf(.975,Kv-1)[...,None]*np.sqrt(np.clip(S2,0,None)/Kv[...,None])
    beat=M-h>0; up=M+h
    pk3=beat[...,0:3].all(-1); far=beat[...,3:6].all(-1)
    pas=far|(pk3&beat[...,9]); opn=pk3&~pas
    b=best[...,None]
    below=np.ones(pas.shape,bool)
    for o in (0,3,6):
        below&=~np.take_along_axis(beat[...,o:o+3],b,-1)[...,0] & (np.take_along_axis(up[...,o:o+3],b,-1)[...,0]<.05)
    stp=~pas&~opn&beat[...,10]&below
    return np.where(pas,0,np.where(opn,1,np.where(stp,2,3))),beat
def simulate(seed,runs,Ks,P,R,c,par=BASE,maxel=3e7):
    """verdict frequencies (len(Ks),4) from right/wrong answers; one path per run, read off at every K"""
    rng=np.random.default_rng(seed); Ks=np.asarray(Ks); Km=Ks[-1]; ed=np.r_[0,Ks[:-1]]
    ch=max(1,min(runs,int(min(maxel/(P*8),1e6)/Km))); out=np.zeros((len(Ks),4)); bt=np.zeros((len(Ks),11)); done=0
    while done<runs:
        b=min(ch,runs-done); y=kinds(rng,b*Km,P,R,c,par).astype(np.float64)
        d=y[:,I]-y[:,J]
        s1=np.add.reduceat(d.reshape(b,Km,-1),ed,axis=1).cumsum(1); s2=np.add.reduceat((d*d).reshape(b,Km,-1),ed,axis=1).cumsum(1)
        ctl=np.add.reduceat(y[:,:3].reshape(b,Km,3),ed,axis=1).cumsum(1)
        Kv=np.broadcast_to(Ks,(b,len(Ks))).astype(float); k=Kv[...,None]
        v,be=judge(s1/k,(s2-s1*s1/k)/(k-1),Kv,ctl.argmax(-1))
        for j in range(4): out[:,j]+=(v==j).sum(0)
        bt+=be.sum(0); done+=b
    return out/runs,bt/runs
# ---------- second method: exact variances, then normal means + Wishart ----------
gx,gw=np.polynomial.hermite_e.hermegauss(48); gw=gw/gw.sum()
def cov_kind(P,R,c,par,n=20000,seed=5):
    """mean and covariance (8x8) of the kind means, by integration over difficulty"""
    m=true_m(np.random.default_rng(seed),n,c,par).astype(float); q=ndtri(m)
    def e2(rho):   # E[ Phi_a Phi_b ] over the shared part with correlation rho
        p=ndtr((q[:,None,:]-rho**.5*gx[None,:,None])/(1-rho)**.5)   # n x nodes x 8
        return np.einsum('kia,kib,i->ab',p,p,gw,optimize=True)/n
    mm=m.T@m/n; W=e2(par['rs'])-mm               # different arms, same problem
    same=np.diag(e2(par['rs']+par['rt']))        # same arm, two answers
    np.fill_diagonal(W,same-np.diag(mm)+(m.mean(0)-same)/R)
    C=cov_dev(par['kind'],par['tau'],par['rho'])+par['su']**2
    return .45+leads(c),C+W/P,W
def normal_verdicts(K,mu,S,runs=20000,seed=3):
    rng=np.random.default_rng(seed); L=np.linalg.cholesky(S+1e-12*np.eye(8))
    xb=mu+(rng.standard_normal((runs,8))@L.T)/K**.5
    B=np.zeros((runs,8,8)); il=np.tril_indices(8,-1); B[:,il[0],il[1]]=rng.standard_normal((runs,28))
    for i in range(8): B[:,i,i]=np.sqrt(rng.chisquare(K-1-i,runs))      # Bartlett
    A=L@B; D=A[:,I,:]-A[:,J,:]; s2=(D*D).sum(-1)/(K-1)
    v,_=judge(xb[:,I]-xb[:,J],s2,np.full(runs,float(K)),xb[:,:3].argmax(1))
    return np.bincount(v,minlength=4)/runs
def normal_K(P,R,c,par=BASE,target=.8,Kmax=40000,runs=20000):
    mu,S,_=cov_kind(P,R,c,par,n=5000); w=V.index(WANT[c]); f=lambda K:normal_verdicts(K,mu,S,runs)[w]
    lo,hi=10,Kmax
    if f(hi)<target: return np.inf
    if f(lo)>=target: return lo
    while hi/lo>1.01 and hi-lo>1:
        mid=int(round((lo*hi)**.5)); mid=min(max(mid,lo+1),hi-1)
        if f(mid)>=target: hi=mid
        else: lo=mid
    return hi
