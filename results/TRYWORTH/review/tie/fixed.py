# own check of points 1-3, tries fixed in advance. d ~ skewed smooth f with slope at 0
import numpy as np, math
from scipy.special import ndtr, gammaln
from scipy.optimize import brentq
phi=lambda x:np.exp(-x*x/2)/math.sqrt(2*math.pi)
gx,gw=np.polynomial.legendre.leggauss(24)
def panels(e):
    e=np.array(e);a,b=e[:-1,None],e[1:,None];return ((b-a)/2*gx+(b+a)/2).ravel(),((b-a)/2*gw).ravel()
s2=4.;s=2.
f=lambda x:.7*phi(x-.5)+.3*phi((x+1.5)/.7)/.7
h=1e-4;f0=float(f(0.));f1=float((f(h)-f(-h))/(2*h));print('f(0)=%.5f slope %.5f'%(f0,f1))
def L(v,rel,ff=f):     # rel = list of functions p_r(d), d signed; returns loss/v
    r=math.sqrt(v);cut=1/r
    e=sorted(set([0.]+[14*2.**-j for j in range(0,40)]+([cut] if cut<14 else [])));u,wu=panels(e);tot=0
    for p in rel:
        up=ff(r*u)*p(r*u)*u*wu;dn=ff(-r*u)*p(-r*u)*u*wu
        A=lambda t:phi(np.subtract.outer(np.atleast_1d(t),u))@up
        B=lambda t:phi(np.add.outer(np.atleast_1d(t),u))@dn
        g=lambda t:float(A(t)[0]-B(t)[0])
        lo,hi=-13.,13.
        t0=lo if g(lo)>0 else hi if g(hi)<0 else brentq(g,lo,hi,xtol=1e-14)
        # sign change A<B below t0
        a,wa=panels(np.linspace(-14,t0,15)) if t0>-14 else (np.array([0.]),np.array([0.]))
        b,wb=panels(np.linspace(t0,14,15));tot+=wa@A(a)+wb@B(b)
    return tot
one=[lambda d:1+0*d]
def worth(n,rel):
    T=L(s2/n,rel)/n;return brentq(lambda m:L(s2/m,one)/m-T,n*.99,n*200,xtol=1e-9,rtol=1e-14)-n
E=lambda p:2**(p/2)*math.gamma((p+1)/2)/math.sqrt(math.pi)
u,w=panels(np.linspace(0,14,30));Q=lambda z:ndtr(-z)
print('point1: loss/v at n=1e4 %.6f, f0/2=%.6f'%(L(s2/1e4,one),f0/2),' share of loss from |d|>1,2,3 s/sqrt n:',[round(4*sum(((x*Q(x))*ww) for x,ww in zip(*panels(np.linspace(a,14,30)))),4) for a in (1,2,3)])
N=(100,1000,10000,100000)
def two(p0,bp,bm,k):
    G=lambda d:np.where(d>0,bp,-bm)*np.minimum(1,np.abs(d))**k
    return [lambda d:p0+G(d),lambda d:1-p0-G(d)]
print('\nlaw, symmetric and asymmetric, skewed f')
for (p0,bp,bm,k) in ((.5,.2,.2,.5),(.3,.5,.2,.5),(.3,.5,.2,.25),(.5,.2,.2,1.),(.3,.5,.2,1.),(.3,.65,.05,1.),(.5,.2,.2,1.1),(.5,.4,.4,1.1),(.3,.5,.2,2.)):
    c=(bp+bm);form=[E(1+k)**2*(c/2)**2/(p0*(1-p0))*s2**k*n**(1-k) for n in N];naive=[E(1+k)**2*c*c*s2**k*n**(1-k) for n in N]
    print('p0 %.2f b+ %.2f b- %.2f k %.2f worth'%(p0,bp,bm,k),[round(worth(n,two(p0,bp,bm,k)),4) for n in N],'mine',[round(x,4) for x in form],'note c=b++b-',round(naive[-1],4))
sm=[lambda d:ndtr(d+.3),lambda d:ndtr(-d-.3)];J=phi(.3)**2/(ndtr(.3)*ndtr(-.3))
print('smooth Phi(d+.3): worth',[round(worth(n,sm),4) for n in N],'s2*J(0)=%.4f'%(s2*J))
print('\nrelation about the size only, skewed f')
for k in (.25,1.):
    ev=[lambda d,k=k:.2+.6*np.minimum(1,np.abs(d))**k,lambda d,k=k:.8-.6*np.minimum(1,np.abs(d))**k]
    print('even, k',k,[round(worth(n,ev),6) for n in N])
def exact_size(n):   # |d| told exactly
    v=s2/n;r=math.sqrt(v);x,wx=panels([0.]+[14*2.**-j for j in range(39,-1,-1)]);d=r*x;x0=-v/(2*d)*np.log(f(d)/f(-d))/r
    T=float((x*(f(d)*ndtr(x0-x)+f(-d)*ndtr(-x0-x)))@wx)/n
    return brentq(lambda m:L(s2/m,one)/m-T,n*.99,n*20,xtol=1e-9,rtol=1e-14)-n
print('|d| told exactly',[round(exact_size(n),6) for n in N])
print('\nthree answers: surely first / surely second with chance b*min(1,|d|)^k, else silent; and the same with a coin flip in place of silence')
b=.4
for k in (1.,1.5,2.,3.):
    g=lambda d,k=k:b*np.minimum(1,np.abs(d))**k
    three=[lambda d:g(d)*(d>0),lambda d:g(d)*(d<0),lambda d:1-g(d)]
    W=[worth(n,three) for n in N];coin=[worth(n,two(.5,b/2,b/2,k)) for n in N]
    print('k',k,'silent',[round(x,4) for x in W],'mine',[round(2*b*s2**(k/2)*E(k+2)/(k+2)*n**(1-k/2),4) for n in N],'coin flip',[round(x,4) for x in coin])
print('\nk=0')
a=lambda t:t*ndtr(t)+phi(t)
t,wt=panels(np.linspace(-14,14,1400))
G=lambda x,y:float(np.minimum(x*a(t),y*a(-t))@wt)
for q1,q2 in ((.6,.6),(.7,.7),(.9,.9),(.99,.99),(.3,.3),(.9,.5),(.8,.6),(.9,.1),(.9,.3),(1.,.4)):
    K=G(q1,1-q2)+G(1-q1,q2);sh=1/(2*K)-1
    rel=[lambda d:np.where(d>0,q1,1-q2),lambda d:np.where(d>0,1-q1,q2)]
    print('says first right %.2f, second right %.2f (mean %.2f): share %.4f, of the rival\'s tries %.4f, bill saved %.4f'%(q1,q2,(q1+q2)/2,sh,sh/(1+sh),1-1/math.sqrt(1+sh)),'exact at n=1e4 %.4f'%(worth(1e4,rel)/1e4 if q1 in(.9,.7,.8) else float('nan')))
print('\npoint 3: least total bill, c=1, saving in bill (unit: price of a try) against stakes w')
def bill(w,rel):
    from scipy.optimize import minimize_scalar
    o=minimize_scalar(lambda y:math.exp(y)+w*s2/math.exp(y)*L(s2/math.exp(y),rel),bounds=(1,16),method='bounded',options=dict(xatol=1e-7));return o.fun
Ws=(1e4,1e6,1e8,1e10)
B0=[bill(w,one) for w in Ws];print('none',[round(x,3) for x in B0],'formula',[round(2*math.sqrt(w*f0*s2/2),3) for w in Ws])
for nm,rel in (('q=.9',two(.5,.4,.4,0.)),('q=.7',two(.5,.2,.2,0.)),('k=.5',two(.5,.2,.2,.5)),('k=.25',two(.5,.2,.2,.25)),('k=1',two(.5,.2,.2,1.)),('k=2',two(.5,.2,.2,2.))):
    S=[x-bill(w,rel) for w,x in zip(Ws,B0)];print(nm,'saves',[round(x,3) for x in S],'share',[round(x/y,4) for x,y in zip(S,B0)],'growth exponent in w %.3f'%(math.log(S[-1]/S[-2])/math.log(100)))
