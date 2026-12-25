import numpy as np, itertools
from scipy.stats import norm,t
from scipy.optimize import brentq
rng=np.random.default_rng(7)
print("1. Kinds: 20 kinds, true lead 5 or 10, interval over kinds (t, 19 df); s = how much the lead differs from kind to kind (points)")
print("problems dis | s | half-width | seen at 5 | seen at 10 | false alarm at 0")
for n,dis in [(235,.3),(940,.3),(10**7,.3)]:
    for s in (0,.05,.10):
        row=[]
        for lead in (.05,.10,0):
            x=lead+rng.normal(0,np.sqrt(s*s+dis/(n/20)),(40000,20)); m=x.mean(1); h=t.ppf(.975,19)*x.std(1,ddof=1)/np.sqrt(20)
            row.append(((m-h)>0).mean()); hw=h.mean()
        print(f"{n:8d} {dis:.0%} | {100*s:3.0f} | {100*hw:4.1f} | {row[0]:.2f} | {row[1]:.2f} | {row[2]:.3f}")

print("\n2. T1 odds = belief about the true lead x chance to pass (rule as written, four rivals)")
xs,ws=np.polynomial.hermite_e.hermegauss(80); ws=ws/ws.sum()
f=lambda p,r:norm.cdf((norm.ppf(p)+np.sqrt(r)*xs)/np.sqrt(1-r))
def dis_(p,q,r): a,b=f(p,r),f(q,r); return ws@(a*(1-b)+b*(1-a))
pats=np.array(list(itertools.product([0,1],repeat=5)))
def passp(n,dis,lead,gap,S=6000):
    p=[.45+lead]+[.45]+[.45-gap]*3
    r=0. if dis_(p[0],p[1],0)<=dis else brentq(lambda r:dis_(p[0],p[1],r)-dis,0,.999)
    c=np.array([f(q,r) for q in p]); pr=np.array([ws@np.prod(np.where(pt[:,None]==1,c,1-c),0) for pt in pats])
    N=rng.multinomial(n,pr/pr.sum(),size=S)/n; ok=np.ones(S,bool)
    for k in range(1,5):
        d=pats[:,0]-pats[:,k]; m=N@d; h=1.96*np.sqrt((N@(d*d)-m*m)/n); ok&=(m>=.05-1e-12)&(m-h>0)
    return ok.mean()
grid=np.arange(-.12,.2001,.02)
for n,dis in [(235,.3),(390,.5),(940,.3)]:
    for gap in (0,.04):
        pp=np.array([passp(n,dis,g,gap) for g in grid])
        out=[]
        for mu,sd in [(0,.03),(.01,.04),(.03,.05),(.05,.05)]:
            w=norm.pdf(grid,mu,sd); out.append(f"N({100*mu:.0f},{100*sd:.0f}): {(w*pp).sum()/w.sum():.3f}")
        print(f"{n} {dis:.0%} other three rivals weaker by {100*gap:.0f}: "+"  ".join(out)+f"  | sure lead 7.5 -> {passp(n,dis,.075,gap):.2f}")

print("\n3. B against A with made vectors, nothing trained. 6 fields x 20 builds, one problem each; far relative = same build, other field.")
def unit(x): return x/np.linalg.norm(x,axis=-1,keepdims=True)
def hit(V,Fi,Bi,k=10):
    S=unit(V)@unit(V).T; np.fill_diagonal(S,-9); o=np.argsort(-S,1)[:,:k]
    return np.mean([(Bi[o[i]]==Bi[i]).any() for i in range(len(V))])
F,Bn,K=6,20,32; res={}
for rep in range(40):
    Fi=np.repeat(np.arange(F),Bn); Bi=np.tile(np.arange(Bn),F)
    fc=rng.normal(size=(F,K)); b2=rng.normal(size=(Bn,2*K)); ns=2.2
    code=b2[Bi]+ns*rng.normal(size=(F*Bn,2*K))         # a build code of 64 numbers
    half=code[:,:K]; word=1.6*fc[Fi]+.6*rng.normal(size=(F*Bn,K))
    word=unit(word)*np.linalg.norm(half,axis=1,keepdims=True)
    both=np.hstack([word,half])
    for nm,V in [("A read 1: all 64 numbers obey only the two build demands",code),("A read 2: words and build share one vector, asked as a whole",both),("B: 32 word + 32 build, only the build half asked",half),("A read 3: the vector of read 2, a read-out that may ignore words",both@np.diag([0]*K+[1]*K)),("words only",word),("chance",rng.normal(size=both.shape))]:
        res.setdefault(nm,[]).append(hit(V,Fi,Bi))
for k,v in res.items(): print(f"  {np.mean(v):.2f} (sd over 40 draws {np.std(v):.2f})  {k}")

print("\n4. T5 selection: a solver that solves everything with chance q whatever it is shown")
for q in (.2,.3,.5): print(f"  q={q}: 'solved with both, with neither alone' in one try each = {q*(1-q)**2:.3f} of all problems")
print("\n5. T2, both rules at once: reading .80, address .66 -> address finds",round(.66/.80,3),"of reading; 400 questions, 30% disagree: lead 14 +-",round(196*np.sqrt((.3-.14**2)/400),1))
