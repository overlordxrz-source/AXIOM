# own check of point 4: closed form of E max of three normals (orthant probabilities + tie densities), own bivariate cdf
import numpy as np, math
from scipy.special import ndtr
from scipy.optimize import brentq
phi=lambda x:math.exp(-x*x/2)/math.sqrt(2*math.pi);gx,gw=np.polynomial.legendre.leggauss(60);inv=np.linalg.inv
def bvn(h,k,r):  # P(X<h,Y<k)
    a=math.asin(max(-1,min(1,r)));th=a/2*(gx+1);s=np.sin(th);return ndtr(h)*ndtr(k)+a/2*float(gw@np.exp(-(h*h+k*k-2*h*k*s)/(2*np.cos(th)**2)))/(2*math.pi)
I=np.eye(3);con=lambda i,j:I[i]-I[j]
def ties(mu,V):
    o={}
    for i,j,k in ((0,1,2),(0,2,1),(1,2,0)):
        l,q=con(i,j),con(i,k);s2=l@V@l;b=q@V@l/s2;o[i,j]=phi(l@mu/math.sqrt(s2))/math.sqrt(s2)*ndtr((q@mu-b*(l@mu))/math.sqrt(q@V@q-b*b*s2))
    return o
def lead(mu,V):
    out=[]
    for i in range(3):
        j,k=[x for x in range(3) if x!=i];a,b=con(i,j),con(i,k);sa,sb=math.sqrt(a@V@a),math.sqrt(b@V@b);out.append(bvn(a@mu/sa,b@mu/sb,a@V@b/(sa*sb)))
    return out
def Emax(mu,V):return float(np.dot(mu,lead(mu,V)))+sum(d*(con(*p)@V@con(*p)) for p,d in ties(mu,V).items())
rng=np.random.default_rng(77);mu=np.array([.3,-.2,.1]);A=rng.normal(size=(3,3));V=A@A.T+.1*I;x=rng.multivariate_normal(mu,V,size=2000000).max(1);print('E max closed form %.5f simulation %.5f +- %.5f'%(Emax(mu,V),x.mean(),x.std()/2000**.5/1000**.5))
D=rng.normal(size=(3,3));D=D+D.T;h=1e-4;print('identity: finite difference %.8f, half sum t e\'De %.8f'%((Emax(mu,V+h*D)-Emax(mu,V-h*D))/(2*h),.5*sum(d*(con(*p)@D@con(*p)) for p,d in ties(mu,V).items())))
def worth(mu,P,Si,R,n):
    f=lambda M:Emax(mu,inv(P)-inv(P+M));T=f(n*Si+R);hi=np.linalg.eigvals(inv(Si)@R).real.max();g=lambda m:f((n+m)*Si)-T
    return brentq(g,-.5*min(1,n),hi*1.05+1,xtol=1e-9)
def limit(mu,P,Si,R):
    S=inv(Si);w=ties(mu,inv(P));return sum(d*(con(*p)@S@R@S@con(*p)) for p,d in w.items())/sum(d*(con(*p)@S@con(*p)) for p,d in w.items())
def pairs(Si,R):S=inv(Si);return [con(*p)@S@R@S@con(*p)/(con(*p)@S@con(*p)) for p in ((0,1),(0,2),(1,2))]
spd=lambda a:(lambda m:a*m@m.T/4+.03*a*I)(rng.normal(size=(3,4)))
bad=0;gap=[];eg=[]
for t in range(40):
    mu=rng.normal(0,.4,3);P=inv(spd(1.));Si=inv(spd(2.));v=rng.normal(size=3);R=np.outer(v,v)*rng.uniform(.1,3) if t%2 else spd(1.);e=np.linalg.eigvals(inv(Si)@R).real
    for n in (.5,3.,30.,300.):
        x=worth(mu,P,Si,R,n);bad+=not(e.min()-1e-4<=x<=e.max()+1e-4)
    l=limit(mu,P,Si,R);gap.append([abs(worth(mu,P,Si,R,n)/l-1) for n in (100.,1000.)]);pr=pairs(Si,R);eg.append((e.min(),min(pr),l,max(pr),e.max()))
gap=np.array(gap);print('outside the range (of 160):',bad,' relative gap to the limit, median and max, n=100:',np.median(gap[:,0]).round(4),gap[:,0].max().round(4),'n=1000:',np.median(gap[:,1]).round(5),gap[:,1].max().round(5))
print('smallest ratio, smallest over pairs, limit, largest over pairs, largest ratio'); [print([round(float(z),3) for z in q]) for q in eg[:6]]
one=np.ones(3);print('level only, equal independent noise: ratio range 0 ..',np.linalg.eigvals(5*np.outer(one,one)).real.max().round(3),'worth',[round(worth(np.array([.1,0,-.1]),I,I,5*np.outer(one,one),n),6) for n in (1.,10.,100.)])
Si=np.diag([1.,1/4,1/9]);R=5*np.outer(one,one);print('level only, unequal noise (var 1,4,9): worth',[round(worth(np.array([.1,0,-.1]),I,Si,R,n),4) for n in (1.,10.,100.,1000.)],'limit',round(limit(np.array([.1,0,-.1]),I,Si,R),4))
# near triple tie, strongly correlated prior
mu=np.zeros(3);P=inv(np.array([[1,.999,.999],[.999,1,.999],[.999,.999,1]]));R=np.diag([1.,0,0]);print('near-equal ways (prior sd of differences .045): worth',[(n,round(worth(mu,P,I,R,n),4)) for n in (1.,10.,100.,1000.,1e4)],'limit',round(limit(mu,P,I,R),4))
# the example
mu=np.array([0.,0.,-6.]);C=np.diag([.05,.05,4.]);P=inv(C);e01=con(0,1);print('example: chance that way 3 leads %.5f'%lead(mu,C)[2]);ex=lambda R:np.trace(C-inv(P+R))/np.trace(C)
for r in (25.,250.,2500.):
    R=r*np.outer(I[2],I[2]);print('R on way 3 =',r,'explains %.4f of all variation, worth'%ex(R),[(n,round(worth(mu,P,I,R,n),4)) for n in (10.,100.,1000.,1e4,1e5)],'limit %.4f'%limit(mu,P,I,R))
R=.5*np.outer(e01,e01);dv=e01@C@e01;print('leaders: explains %.5f of all, %.4f of the difference between the leaders, worth'%(ex(R),1-(e01@inv(P+R)@e01)/dv),[(n,round(worth(mu,P,I,R,n),4)) for n in (10.,100.,1000.)],'limit %.4f'%limit(mu,P,I,R));print('one try itself explains %.4f of all variation, %.4f of the leaders\' difference'%(ex(I),1-(e01@inv(P+I)@e01)/dv))
