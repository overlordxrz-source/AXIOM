"""main figures again; |d| told exactly (closed form, two-point test)"""
import numpy as np, time
from multiprocessing import Pool
import dp
from scipy.integrate import quad
F={'flat':dp.flat,'peak':dp.peak}
def job(a):
    d,kind,par,c=a; f=F[d]
    if kind=='none': return dp.solve(c,dp.one,f)/c
    if kind=='lead': return 2*dp.solve(c,dp.lead(*par),f)/c
    q,t=par; g=lambda x:1-q+(2*q-1)*(np.abs(x)>t); return (dp.solve(c,g,f,(t,))+dp.solve(c,lambda x:1-g(x),f,(t,)))/c
def exactsize(c,f):
    x,w=dp.nodes(lo=1e-6,r=1.02); M=np.arange(0,int(14*c**(-1/3)*1.0)+60)[:,None]
    L=np.log1p(x)-np.log1p(-x); T=np.tanh(np.minimum(M*L/2,300)); b=(x*(1-T)/2+c*M*T/x).min(0); return (2*f(x)*w*b).sum()/c
if __name__=='__main__':
    t=time.time(); R=[('flat','none',0),('peak','none',0),('flat','lead',(1.,1.)),('flat','lead',(0,.8)),('flat','lead',(.25,.8)),('flat','lead',(.5,.8)),('flat','lead',(.75,.8)),('flat','lead',(1,.8)),('flat','lead',(2,.8)),('peak','lead',(.5,.8)),('flat','size',(.9,.5)),('flat','size',(1.,.5)),('flat','size',(.7,.5))]
    C=(1e-4,1e-5,1e-6); J=[(*r,c) for c in C[::-1] for r in R]
    with Pool(6) as P: G=dict(zip(J,P.map(job,J,1)))
    for r in R: print(r,*(f"{(G[(*r,c)] if r[1]=='none' else G[(r[0],'none',0,c)]-G[(*r,c)]):10.4f}" for c in C))
    B={'flat':{1e-3:19.674,1e-7:615.150},'peak':{1e-3:27.639,1e-7:1148.244}}
    for d in F:
        for c in (1e-3,*C,1e-7):
            b=B[d][c] if c in B[d] else G[(d,'none',0,c)]; s=b-exactsize(c,F[d]); print(d,f'|d| told exactly, c={c:.0e}: saves {s:.3f} tries of {b:.3f} = {s/b:.4f}')
    print(time.time()-t)
