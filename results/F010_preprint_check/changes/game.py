# n=2,K=1 from the definition. Lower bound: LP, reader completely free (behaviour q[i,v,t,j]=P(query i, slot j | value v, threshold t), common p),
# adversary restricted to a grid. Upper bound: explicit reader evaluated on a fine grid of all lists, all thresholds.
import numpy as np, itertools
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
lam=(0.25,0.125)
def c(a,j,t): return sum(lam[i]*max(a[i]-t,0) for i in range(j))+sum(lam[i]*max(t-a[i],0) for i in range(j,2))
def lp(vals,ts):
    idx={};
    for i in range(2):
        for v in vals:
            for t in ts:
                for j in range(3): idx[i,v,t,j]=len(idx)
    P=len(idx); Z=P+1; N=P+2
    lists=[(x,y) for x in vals for y in vals if x<=y]
    A=lil_matrix((len(lists)*len(ts),N)); r=0
    for a in lists:
        for t in ts:
            for i in range(2):
                for j in range(3): A[r,idx[i,a[i],t,j]]+=c(a,j,t)
            A[r,Z]=-1; r+=1
    E=lil_matrix((2*len(vals)*len(ts),N)); b=[]; r=0
    for i in range(2):
        for v in vals:
            for t in ts:
                for j in range(3): E[r,idx[i,v,t,j]]=1
                E[r,P]=-1 if i==0 else 1; b.append(0 if i==0 else 1); r+=1
    cc=np.zeros(N); cc[Z]=1
    s=linprog(cc,A_ub=A.tocsr(),b_ub=np.zeros(A.shape[0]),A_eq=E.tocsr(),b_eq=b,bounds=[(0,None)]*P+[(0,1),(None,None)],method='highs')
    return s.fun,s.x[P]
z0=0.0253569781053862; p0=32*z0
print('LP grid lists {0,1}, t in {t*,1/2}:',lp([0,1],[0.43532079614087987,0.5]))
print('LP lists on 5 values, 21 t    :',lp([0,.25,.5,.75,1],[round(k/20,4) for k in range(21)]))
print('LP lists on 9 values, t incl t*:',lp([k/8 for k in range(9)],[k/16 for k in range(17)]+[0.43532079614087987]))
def reader(t,p,z):
    al=max(0,1-8*z/(p*t)) if t>0 else 0
    be=min(1,4*z/((1-p)*(1-t))) if t<1 else 1
    return al,be
def upper(p,z,m=60,mt=2001):
    w=0;arg=None
    g=np.linspace(0,1,m+1)
    for t in np.linspace(0,1,mt):
        al,be=reader(t,p,z)
        vals=sorted(set(list(g)+[t,max(t-1e-9,0)]))
        a1=np.array(vals)[:,None]; a2=np.array(vals)[None,:]
        C=[ .25*np.maximum(t-a1,0)+.125*np.maximum(t-a2,0), .25*np.maximum(a1-t,0)+.125*np.maximum(t-a2,0), .25*np.maximum(a1-t,0)+.125*np.maximum(a2-t,0)]
        r1=np.where(a1<t, al*C[2]+(1-al)*C[1], C[0]); r2=np.where(a2<t, C[2], be*C[1]+(1-be)*C[0])
        L=np.where(a1<=a2,p*r1+(1-p)*r2,-1)
        k=np.unravel_index(L.argmax(),L.shape)
        if L[k]>w: w=L[k];arg=(t,vals[k[0]],vals[k[1]])
    return w,arg
print('explicit reader, all lists on a grid, sup loss:',upper(p0,z0),' claimed',z0)
for dp in (-.02,.02):
    # v(p) formula against LP with p fixed is covered by the LP optimum; negative control: other p
    ts=np.linspace(1e-6,1-1e-6,200001); p=p0+dp
    G=ts*(1-ts)/(1-ts+ts**2)*(p*(1-ts)/8+(1-p)*ts/4)
    print('p',p,'max(G,p/32,(1-p)/16)=',max(G.max(),p/32,(1-p)/16))
# v(p,t)=max(G,pt(1-t)/8,(1-p)t(1-t)/4) versus direct 2-variable LP
rng=np.random.default_rng(0); worst=0
for _ in range(400):
    p,t=rng.random(2)
    if _<100: p=min(1,max(0,rng.choice([0,1,1e-3,1-1e-3])))
    A=[[-p*t/8,0,-1],[p*(1-t)/8,-(1-p)*t/4,-1],[0,(1-p)*(1-t)/4,-1]]; b=[-p*t/8,-(1-p)*t/4,0]
    s=linprog([0,0,1],A_ub=A,b_ub=b,bounds=[(0,1),(0,1),(None,None)],method='highs')
    f=max(t*(1-t)/(1-t+t*t)*(p*(1-t)/8+(1-p)*t/4),p*t*(1-t)/8,(1-p)*t*(1-t)/4)
    worst=max(worst,abs(s.fun-f))
print('v(p,t) formula vs LP, worst gap over 400 (incl. p near/at 0,1):',worst)
