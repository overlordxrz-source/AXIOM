# exact optimal stopping: a try is +1 with chance (1+d)/2, else -1; d uniform on (-1,1); price c per try, loss |d|. Also same-n-for-all and n-chosen-per-answer, same relations.
import numpy as np, math, sys, time
from scipy.special import gammaln
c=float(sys.argv[1]);H=float(sys.argv[2]) if len(sys.argv)>2 else 8.;zb=float(sys.argv[3]) if len(sys.argv)>3 else 7.5
gx,gw=np.polynomial.legendre.leggauss(12)
e=[0.]+[2.**-j for j in range(13,-1,-1)];x=np.concatenate([(q-p)/2*gx+(q+p)/2 for p,q in zip(e,e[1:])]);w=np.concatenate([(q-p)/2*gw for p,q in zip(e,e[1:])])
d=np.concatenate([-x[::-1],x]);wd=np.concatenate([w[::-1],w])/2;ad=np.abs(d);sg=np.sign(d)
R={}
def sign(nm,g):R[nm]=[(1+sg*g)/2,(1-sg*g)/2]
sign('one free try (control: 1)',ad);R['independent of d (control: 0)']=[.3+0*d,.7+0*d]
sign('k=0, q=.7',.4+0*d);sign('k=0, q=.9',.8+0*d);sign('k=1/4, .5|d|^k',.5*ad**.25);sign('k=3/4, .5|d|^k',.5*ad**.75);sign('k=1, .5|d|',.5*ad);sign('k=2, d^2',ad**2)
sign('knows leader (.9) only if |d|>.5',.8*(ad>.5))
R['size only: is |d|>.5, right .9']=[np.where(ad>.5,.9,.1),np.where(ad>.5,.1,.9)]
R['size only: is |d|>.5, exact']=[1.*(ad>.5),1.*(ad<=.5)]
R['size only: |d| within a factor 4']=[1.*((ad>4.**-(j+1))&(ad<=4.**-j)) for j in range(6)]+[1.*(ad<=4.**-6)]
R['size only, even (1+d^2)/2']=[(1+d*d)/2,(1-d*d)/2]
R['sure with chance .5|d|, else silent']=[.5*ad*(d>0),.5*ad*(d<0),1-.5*ad]
names=list(R);cols=[np.ones_like(d)];own=[-1]
for i,nm in enumerate(names):
    assert np.allclose(sum(R[nm]),1);cols+=R[nm];own+=[i]*len(R[nm])
own=np.array(own);P=np.array(cols).T;m=P.shape[1]
F=np.concatenate([np.where(d>0,d,0)[:,None]*P,np.where(d<0,-d,0)[:,None]*P,P],1)*wd[:,None]
at=np.arctanh(d);l1=np.log1p(-d*d)/2
Nm=int(H*c**(-2/3))+2;t0=time.time()
bound=lambda n:int(zb*math.sqrt(n))+4
W=None;block=64;fixed=np.full(m,np.inf);allsame=np.full(len(names)+1,np.inf);best_n=0;edge=0
for n in range(Nm,-1,-1):
    b=min(bound(n),n)
    if (b-n)%2:b-=1
    S=np.arange(-b,b+1,2)
    if n==Nm or n%block==block-1:
        nb=n-n%block;bb=min(bound(nb+block),nb+block);SA=np.arange(-bb,bb+1);BA=np.exp(np.outer(SA,at)+nb*l1)
    Mx=BA[S+bb]@(F*np.exp((n-nb)*l1)[:,None])
    U,D,M=Mx[:,:m],Mx[:,m:2*m],Mx[:,2*m:];st=np.minimum(U,D)
    # same number for all
    if n<=20/math.sqrt(c):
        lw=gammaln(n+1)-gammaln((n+S)/2+1)-gammaln((n-S)/2+1)-n*math.log(2);lo=np.exp(lw)@st;bl=c*n*(wd@P)+lo
        fixed=np.minimum(fixed,bl);tot=np.array([bl[0]]+[bl[own==i].sum() for i in range(len(names))]);allsame=np.minimum(allsame,tot)
    if W is None: V=st
    else:
        # W on grid Sprev (n+1), outside: stop value there is taken as stop (we force stop at the edge states)
        idx=(S+1-Sp[0])//2;ok=(idx>=1)&(idx<len(Sp));go=np.full_like(st,np.inf);go[ok]=c*M[ok]+.5*(W[idx[ok]]+W[idx[ok]-1]);V=np.minimum(st,go)
        if n>30: edge+=int((go[ok][[0,-1]]<st[ok][[0,-1]]*(1-1e-12)).any())
    W=V;Sp=S
v=W[0];opt=np.array([v[0]]+[v[own==i].sum() for i in range(len(names))]);per=np.array([fixed[0]]+[fixed[own==i].sum() for i in range(len(names))])
print('c %g horizon %d edge-continue %d time %.0fs | bill none: same n %.6g, optimal stopping %.6g (/c^(2/3) = %.4f)'%(c,Nm,edge,time.time()-t0,allsame[0],opt[0],opt[0]/c**(2/3)))
print('%-40s %22s %22s %22s'%('saved in tries (share of bill)','same n for all','n chosen per answer','stop when you like'))
for i,nm in enumerate(names): print('%-40s'%nm,*['%12.4f (%7.4f)'%((z[0]-z[i+1])/c,1-z[i+1]/z[0]) for z in (allsame,per,opt)])
# prediction for clear cases: integral of f KL(relation d||0)/KL(try d||0)
