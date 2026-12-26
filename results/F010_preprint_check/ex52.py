# A°(2,1): LP from the definition (random query + random slot, sequence form), and a hand-derived exact value.
import numpy as np, time
from scipy.optimize import linprog, brentq, minimize_scalar
from scipy.sparse import coo_matrix
def loss(a,j,t): return sum((.25,.125)[i]*max(a[i]-t if i<j else t-a[i],0) for i in range(2))
def lp(N,ts):
    P=[i/N for i in range(N+1)]; T=len(ts); nv=2+2*(N+1)*3*T+1
    id=lambda q,v,k,j:2+((q*(N+1)+v)*T+k)*3+j
    R,C,V=[],[],[];row=0
    for x in range(N+1):
        for y in range(x,N+1):
            for k,t in enumerate(ts):
                for j in range(3):
                    l=loss((P[x],P[y]),j,t)
                    if l: R+=[row,row];C+=[id(0,x,k,j),id(1,y,k,j)];V+=[l,l]
                R.append(row);C.append(nv-1);V.append(-1.);row+=1
    A=coo_matrix((V,(R,C)),shape=(row,nv)); r2=0;R,C,V=[],[],[]
    for q in range(2):
        for v in range(N+1):
            for k in range(T):
                for j in range(3):R.append(r2);C.append(id(q,v,k,j));V.append(1.)
                R.append(r2);C.append(q);V.append(-1.);r2+=1
    R+=[r2,r2];C+=[0,1];V+=[1.,1.];b=np.zeros(r2+1);b[r2]=1
    E=coo_matrix((V,(R,C)),shape=(r2+1,nv));c=np.zeros(nv);c[-1]=1
    r=linprog(c,A_ub=A.tocsr(),b_ub=np.zeros(row),A_eq=E.tocsr(),b_eq=b,bounds=(0,None),method="highs");return r.fun,r.x[0]
for N,ts in [(2,[.5]),(10,[i/10 for i in range(11)]),(16,[i/16 for i in range(17)]),(20,[i/20 for i in range(21)]),(32,[13/32,14/32,15/32,16/32]),(50,[.42,.44,.46,.5])]:
    s=time.time();v,p=lp(N,ts);print("LP N=%d T=%d value %.8f  1/x=%.5f  P(read a1)=%.4f  %.1fs"%(N,len(ts),v,1/v,p,time.time()-s),flush=True)
# hand derivation: al=pi/8, be=(1-pi)/4; Z(t)=max{t(1-t)al, t(1-t)be, t(1-t)((1-t)al+t be)/(1-t+t^2)}
def Z(pi):
    al,be=pi/8,(1-pi)/4;t=np.linspace(0,1,200001);u=t*(1-t);return max((u*al).max(),(u*be).max(),(u*((1-t)*al+t*be)/(1-u)).max())
r=minimize_scalar(Z,bounds=(.6,.95),method="bounded",options=dict(xatol=1e-12));print("hand: min over pi of sup_t =",r.fun,"1/x",1/r.fun,"pi",r.x,"pi/32",r.x/32)
import sympy as sp
t,a=sp.symbols('t a'); p=sp.expand(4*t*(1-t)*((1-t)*a+t*(sp.Rational(1,4)-2*a))-a*(1-t+t**2)); d=sp.factor(sp.discriminant(p,t)); print("disc:",d)
print([sp.N(x,15) for x in sp.Poly(sp.factor_list(d)[1][-1][0],a).nroots()])
# direct check of the explicit mixed reader against continuous (a,t)
pi=r.x; z=r.fun; al,be=pi/8,(1-pi)/4; rng=np.random.default_rng(1);w=0
def el(a1,a2,t):
    p2=1. if t<=0 else 0.
    if a1>=t: L1=0.
    else:
        s=t-a1;p=max(0,1-z/(al*s));L1=pi*(p*loss((a1,a2),2,t)+(1-p)*loss((a1,a2),1,t))
    if a2<t:L2=0.
    else:
        y=a2-t;q=1. if y==0 else min(1,z/(be*y));L2=(1-pi)*(q*loss((a1,a2),1,t)+(1-q)*loss((a1,a2),0,t))
    return L1+L2
for _ in range(200000):
    x=np.sort(rng.random(2));tt=rng.random()
    if _%2: x[0]*=rng.random()<.5; x[1]=1-(1-x[1])*(rng.random()<.5); x.sort(); tt=.3+.3*tt
    w=max(w,el(x[0],x[1],tt))
print("explicit reader, worst of 200000 inputs",w,"<=",z)
