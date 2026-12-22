import numpy as np
from scipy.integrate import solve_ivp, quad
# (1) their two-weight claim, by an independent integrator
def jump(y0,upto=.5):
    f=lambda t,y:[np.prod(np.delete(y,i))*(1-np.prod(y)) for i in range(len(y))]
    e=lambda t,y:np.prod(y)-upto; e.terminal=True; return solve_ivp(f,(0,1e6),y0,events=e,rtol=1e-11,atol=1e-14,method='DOP853').t[-1]
rng=np.random.default_rng(0); err=[];T=[];tight=[]
for _ in range(40):
    b=np.exp(rng.uniform(np.log(.15),np.log(1.5))); a=.02/b; w=.02; wd=(1-w)*(a*a+b*b); D2=(wd/(1-w))**2-4*w*w
    p=quad(lambda v:1/((1-v)*np.sqrt(D2+4*v*v)),w,.5)[0]; t=jump([a,b]); T.append(t); err.append(abs(p/t-1))
print('two weights: same output .02, times %.2f to %.2f; from output and rate: largest error %.1e'%(min(T),max(T),max(err)))
# (2) three weights: same output AND same rate of change now
w=.02; out=[]
for R in (.02,.1):                                       # R = (bc)^2+(ac)^2+(ab)^2, rate = (1-w)R
    ts=[]
    for a in np.geomspace(.02,3,400):                    # bc = w/a =: p ; b^2+c^2 = (R-p^2)/a^2
        p=w/a; s=(R-p*p)/a**2
        if s<2*p: continue
        b2=(s+np.sqrt(s*s-4*p*p))/2; b=np.sqrt(b2); c=p/b; y=np.array([a,b,c]); assert abs(np.prod(y)-w)<1e-12 and abs((b*c)**2+(a*c)**2+(a*b)**2-R)<1e-9; ts.append((jump(y),a,b,c))
    lo,hi=min(ts),max(ts); print('three weights, output .02 and rate %.4f in every run: time to 1/2 from %.2f to %.2f (factor %.2f)'%((1-w)*R,lo[0],hi[0],hi[0]/lo[0]),'starts',np.round(lo[1:],3),np.round(hi[1:],3))
# (3) a gated weight with weight decay: loss = (1-relu(1-b)*K)^2/2 + lam b^2/2
lam,K,h=.1,4.,1e-3
for b0 in (1.5,2.,3.,5.):
    b=b0;t=0;path=0;jumped=None;first=None
    while jumped is None:
        o=K*max(0.,1-b); g=(-(1-o)*-K*1.0 if b<1 else 0.)   # d/db of data loss = (o-1)*do/db ; do/db=-K for b<1
        g=(o-1)*(-K) if b<1 else 0.; g+=lam*b
        if o>0 and first is None: first=t; path_before=path; 
        if o>=.5: jumped=t
        b-=h*g; path+=abs(h*g); t+=h
    print('gate: start %.1f  output exactly 0 and data loss exactly 1/2 until t=%.2f (ln(b0)/lam=%.2f), output 1/2 at %.2f; hidden path walked meanwhile %.2f, fall in data loss meanwhile 0'%(b0,first,np.log(b0)/lam,jumped,path_before))
