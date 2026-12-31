"""gap world, size with errors, far prices: does it arrive, and how fast? (own recursion, whole triangle)"""
import numpy as np, time
from multiprocessing import Pool
from numpy.polynomial.legendre import leggauss
from scipy.special import gammaln
G=.2; gx,gw=leggauss(30); e=np.r_[np.linspace(G,.5,9),np.linspace(.5,1,13)[1:]]; a,b=e[:-1,None],e[1:,None]; X=((b-a)/2*gx+(a+b)/2).ravel(); W=((b-a)/2*gw).ravel()/(2*(1-G))
def bill(lc,g,N):
    c=np.exp(lc); h=np.arange(N+1.)[:,None]; k=gammaln(N+1)-gammaln(h+1)-gammaln(N-h+1)-N*np.log(2); u,v=np.log1p(X),np.log1p(-X)
    A=np.empty((3,N+1))
    for q in np.array_split(np.arange(N+1),40):
        P=np.exp(k[q]+h[q]*u+(N-h[q])*v)*g(X)*W; M=np.exp(k[q]+h[q]*v+(N-h[q])*u)*g(X)*W; A[:,q]=M@X,P@X,P.sum(1)+M.sum(1)
    V=np.minimum(A[0],A[1])
    for n in range(N-1,-1,-1):
        r=np.arange(1.,n+2)/(n+1); s=r[::-1]; A=A[:,1:]*r+A[:,:-1]*s; V=np.minimum(np.minimum(A[0],A[1]),c*A[2]+V[1:]*r+V[:-1]*s)
    return V[0]/c
def job(a):
    j,i,q=a; lc=-(j+i/4)*np.log(10); N=int(6000+j*110)
    g=(lambda d:q-(2*q-1)*(d>.5)); return bill(lc,g,N)
if __name__=='__main__':
    t=time.time(); J=(20,40,80,140); T=[(j,i,q) for j in J[::-1] for i in range(4) for q in (.5,.9,.1,.7,.3)]
    with Pool(6) as P: R=dict(zip(T,P.map(job,T,1)))
    for q,lim in ((.9,2.4185),(.7,.4663)):
        s=[np.mean([2*R[j,i,.5]-R[j,i,q]-R[j,i,round(1-q,1)] for i in range(4)]) for j in J]; L=np.array([(j+.375)*np.log(10) for j in J])
        f=np.linalg.lstsq(np.c_[np.ones(4),L**-.5,1/L],s,rcond=None)[0]; f1=np.polyfit(1/L[1:],s[1:],1)[1]
        print(q,'at 1e-',J,np.round(s,4),'limit foretold',lim,'gap*sqrt(L):',np.round((lim-np.array(s))*L**.5,3),'gap*L:',np.round((lim-np.array(s))*L,2),'extrapolated a+b/sqrtL+c/L:',f.round(4),' with 1/L only:',round(f1,4))
    print(time.time()-t)
