# Counterexamples to the rules of section 5 as printed. All scores are made up; no model is run.
import numpy as np
from math import comb,sqrt
from scipy.stats import norm,t,binom
from scipy.integrate import quad
R=np.random.default_rng(20251225)
print('=== T1. 120 kinds x 8 problems, spread of an arm\'s effect between kinds 10 points, common difficulty per problem')
def t1(m,S=600,K=120,q=8,sd=.10,rho=.68):
    """m: arm -> true mean. arms not in FIX get one shared kind effect (the relative's lead varies by kind)."""
    d=R.normal(0,sd,(S,K));sh=R.standard_normal((S,K,q))*sqrt(rho);y={}
    for a,p in m.items():
        pk=np.clip(p+(d if a in('pkg','far','dict','shuf') else 0),.01,.99)*np.ones((S,K))
        y[a]=(sh+R.standard_normal((S,K,q))*sqrt(1-rho)<norm.ppf(pk)[...,None]).mean(2)
    c=t.ppf(.975,K-1)/sqrt(K)
    def iv(a,b): z=y[a]-y[b];M=z.mean(1);H=c*z.std(1,ddof=1);return M-H,M+H
    riv=('none','rand','false');L=lambda f:np.array([iv(f,r)[0] for r in riv]);U=lambda f:np.array([iv(f,r)[1] for r in riv])
    mean=np.array([y[r].mean(1) for r in riv]);best=mean.argmax(0)
    ub=lambda f:U(f)[best,np.arange(S)]      # upper end against the best-SCORING rival
    P=(L('pkg')>0).all(0);near=iv('near','rand')[0]>0
    stop=~P&near&(ub('pkg')<.05)&(ub('far')<.05)&(ub('dict')<.05)
    stop2=~P&near&(U('pkg').min(0)<.05)&(U('far').min(0)<.05)&(U('dict').min(0)<.05)
    link=(iv('pkg','dict')[0]<=0)&(iv('pkg','dict')[1]<.05)
    label=(L('far')>0).all(0)|(iv('pkg','shuf')[0]>0)
    return dict(PASS=P.mean(),STOP=stop.mean(),STOP_smallest_upper_end=stop2.mean(),far_above_nothing=(iv('far','none')[0]>0).mean(),link_enough=link.mean(),link_and_stop=(link&stop).mean(),pass_and_label_ok=(P&label).mean(),gain_over_nothing=100*(y['far']-y['none']).mean())
def pr(n,d): print(f'  {n}\n     '+' | '.join(f'{k} {v:.2f}' for k,v in d.items()))
pr('a) nothing 45; random, false and every far form 55; near 62: any example helps, the far one as much as any',t1(dict(none=.45,rand=.55,false=.55,pkg=.55,far=.55,dict=.55,shuf=.55,near=.62)))
pr('b) all useless (45), near 52: does the reading "the link is enough" fire together with a stop?',t1(dict(none=.45,rand=.45,false=.45,pkg=.45,far=.45,dict=.45,shuf=.45,near=.52)))
pr('c) any list of the problem\'s own quantities helps by 12, content of the pairs is irrelevant, the far example adds nothing',t1(dict(none=.45,rand=.45,false=.45,pkg=.57,far=.45,dict=.57,shuf=.57,near=.52)))
pr('d) control: the content of the pairs helps by 12, shuffled does not',t1(dict(none=.45,rand=.45,false=.45,pkg=.57,far=.45,dict=.57,shuf=.45,near=.52)))
pr('e) control: the far example alone helps by 12, the dictionary changes nothing (case withdrawn as a stop in section 12)',t1(dict(none=.45,rand=.45,false=.45,pkg=.57,far=.57,dict=.45,shuf=.57,near=.52)))
print('  f) one measured outcome: toughest rival 45, dictionary alone 46.5, package 48.5, all +-2.5: pass; package minus dictionary (-0.5, 4.5) = "the link is enough"; dictionary against its rival (-1, 4): not shown to help')

print('=== Pilot: 100 problems. Can it show the spread between kinds (0 against 10 points)? Does it say yes?')
def pilot(K,q,sd,gain,S=4000,rho=.68):
    d=R.normal(0,sd,(S,K));sh=R.standard_normal((S,K,q))*sqrt(rho)
    f=lambda p:(sh+R.standard_normal((S,K,q))*sqrt(1-rho)<norm.ppf(np.clip(p,.01,.99))[...,None]).astype(float)
    a,b=f(.45+gain+d),f(np.full((S,K),.45));z=a-b
    msb=q*z.mean(2).var(1,ddof=1);msw=z.var(2,ddof=1).mean(1);sd_hat=100*np.sqrt(np.maximum(0,(msb-msw)/q))
    M=z.mean((1,2));H=1.96*z.reshape(S,-1).std(1)/sqrt(K*q); zk=z.mean(2);Hk=t.ppf(.975,K-1)*zk.std(1,ddof=1)/sqrt(K)
    return sd_hat,(M-H>0).mean(),(M-Hk>0).mean()
for K,q in((12,8),(25,4),(50,2)):
    s0,_,_=pilot(K,q,0,0);s10,_,_=pilot(K,q,.10,0);cut=np.quantile(s0,.95)
    print(f'  {K} kinds x {q}: estimated spread, middle 80%: true 0 -> {np.quantile(s0,.1):.0f} to {np.quantile(s0,.9):.0f}; true 10 -> {np.quantile(s10,.1):.0f} to {np.quantile(s10,.9):.0f}; a true spread of 10 told from 0 in {(s10>cut).mean():.2f}')
for g in(.07,.15): _,a,b=pilot(12,8,.10,g);print(f'  near relative truly +{100*g:.0f}: "yes" in {a:.2f} (problems counted as independent), {b:.2f} (interval over 12 kinds)')

print('=== T2. pool 150; address and reader scores normal, true one higher by 2.0 / 3.5 (the numbers of the earlier check)')
def rec(d,k,P=150): return quad(lambda x:norm.pdf(x-d)*binom.cdf(k-1,P-1,norm.sf(x)),-8,12,limit=200)[0]
for k in(1,5,10,30,50):
    a,r,c=rec(2.,k),rec(3.5,k),k/150;E=(a-c)-.8*(r-c);s=1.96*sqrt((a*(1-a)+.64*r*(1-r))/1000)
    print(f'  a) first {k:2d}: address {a:.2f} reading {r:.2f} chance {c:.2f}: E {E:+.3f} +- {s:.3f} -> {"pass" if E+s<0 else "stop" if E-s>0 else "undecided"}')
def none_rule(d,tau,k=10,P=150,N=20000):
    s=R.standard_normal((N,P));s[:,0]+=d;top=s.max(1);rank=(s>s[:,:1]).sum(1);return ((rank<k)&(top>tau)).mean(),(R.standard_normal((N,P)).max(1)>tau).mean()
c=10/150;a,wa=none_rule(2.,-9)
for tau in(-9,3.0,3.5,4.0):
    r,wr=none_rule(3.5,tau);E=(a-c)-.8*(r-c);print(f'  b) reader says "none" below {tau:4.1f}: finds {r:.2f}, wrong acceptances {wr:.2f}; address never says none: finds {a:.2f}, wrong acceptances {wa:.2f}; E {E:+.2f} -> {"pass" if E<-.05 else "stop" if E>.05 else "undecided"}')
def t2(a,r,c,n,S=20000):
    A=R.binomial(n,a,S)/n;B=R.binomial(n,r,S)/n;e=(A-c)-.8*(B-c);h=1.96*np.sqrt((A*(1-A)+.64*B*(1-B))/n);ab=B-1.96*np.sqrt(B*(1-B)/n)>c
    return (ab&(e-h>0)).mean(),(ab&(e+h<0)).mean()
for a,r in((.18,.15),(.30,.30),(.40,.40)):print('  c) both poor, first 10 of 150, chance .07, 1,000 questions: address %.2f reading %.2f -> stop %.2f, pass %.2f'%(a,r,*t2(a,r,.067,1000)))
print('  d) address .30, reading .30, hand-made address by build .90: same stop, although an address by build finds three times as much')

print('=== T3. intervals: A is truly no better than A0 over kinds of build, but the gain differs between kinds by 10 points')
def t3(K,F=5,St=5,S=20000):
    g=R.normal(0,10,(S,1,1,K));noise=R.normal(0,4,(S,F,St,K));y=g+noise+R.normal(0,2,(S,F,1,1))+R.normal(0,2,(S,1,St,1))
    cell=y.mean(3).reshape(S,-1);n=F*St;z=cell.mean(1)/(cell.std(1,ddof=1)/sqrt(n));f=y.mean((2,3));zf=f.mean(1)/(f.std(1,ddof=1)/sqrt(F));k=y.mean((1,2));zk=k.mean(1)/(k.std(1,ddof=1)/sqrt(K))
    return (z>t.ppf(.975,n-1)).mean(),(zf>t.ppf(.975,F-1)).mean(),(zk>t.ppf(.975,K-1)).mean(),((zf>t.ppf(.975,F-1))&(zk>t.ppf(.975,K-1))).mean()
for K in(20,120):print(f'  {K} kinds, 5 left-out fields that hold the same kinds, 5 starts: "A beats A0" falsely in %.2f (cells field x start), %.2f (fields), %.2f (kinds), %.2f (fields AND kinds both above 0); should be .025'%t3(K))

print('=== T5, first part')
def surv(pb,p1,p2,n=3,need=2): return sum(comb(n,j)*pb**j*(1-pb)**(n-j) for j in range(need,n+1))*(1-p1)**n*(1-p2)**n
def t5(cand,groups,S=4000):
    """groups: list of (share, p both, p piece1, p piece2, p wrong pair, p nothing) per single try. Picking: both right >=2 of 3, each alone never in 3."""
    res=[]
    for _ in range(S):
        n=[R.binomial(cand,g[0]*surv(*g[1:4])) for g in groups];N=sum(n)
        if N<5: res.append((N,0,0));continue
        g=np.repeat(np.array(groups),n,0);two=lambda p:(R.random((2,N))<p).any(0).astype(float)
        b=two(g[:,1]);o=((R.random(N)<g[:,2])|(R.random(N)<g[:,3])).astype(float);w=two(g[:,4]);z=two(g[:,5])
        iv=[((b-x).mean(),1.96*(b-x).std()/sqrt(N)) for x in(o,w,z)];P=all(m-h>0 for m,h in iv);m,h=iv[int(np.argmax([x.mean() for x in(o,w,z)]))]
        res.append((N,P,(not P) and m+h<5/100))
    r=np.array(res,float);return r[:,0].mean(),r[:,1].mean(),r[:,2].mean()
def line(n,*a):
    r=t5(*a);print(f'  {n}: {r[0]:.0f} problems survive the picking, helps {r[1]:.2f}, stop {r[2]:.2f}')
line('a) piece 1 alone solves half of the tries, piece 2 is useless; 1,000 candidates',1000,[(1,.5,.5,0,0,0)])
line('a) the same with 10% instead of a half; 1,000 candidates',1000,[(1,.1,.1,0,0,0)])
line('a) the same with 10%; 20,000 candidates',20000,[(1,.1,.1,0,0,0)])
print('     without picking, either-of-two: both %.2f, one try each %.2f, two tries with piece 1 alone %.2f'%(1-.5**2,.5,1-.5**2))
line('b) piece 1 works only beside ANY second text (.7; alone .1), piece 2 is useless; "wrong pair" read as two wrong pieces',1000,[(1,.7,.1,.1,.1,.1)])
line('b) the same, "wrong pair" read as piece 1 with a wrong partner',1000,[(1,.7,.1,.1,.7,.1)])
for c in(1000,10000):line(f'c) no soup anywhere: every try solves 30%, whatever is handed over; {c} candidates',c,[(1,.3,.3,.3,.3,.3)])
line('d) one problem in 50 truly needs both pieces (.9 against .02), the rest solves .02 whatever is given; 1,000 candidates',1000,[(.02,.9,.02,.02,.02,.02),(.98,.02,.02,.02,.02,.02)])
line('d) every problem truly needs both; 1,000 candidates',1000,[(1,.9,.02,.02,.02,.02)])

print('=== T5 first part again with the replacement rule: rivals, each with two tries: piece 1, piece 2, piece 1 with a wrong partner, piece 2 with a wrong partner, nothing')
print('  (a first replacement gave the two wrong-partner pairs one try each: "piece 1 beside any second text" then still passed, 1.00; withdrawn)')
def t5new(cand,groups,S=3000):
    """groups: share, both, piece1, piece2, piece1 with a wrong partner, piece2 with a wrong partner, nothing"""
    res=[]
    for _ in range(S):
        n=[R.binomial(cand,g[0]*surv(*g[1:4])) for g in groups];N=sum(n)
        if N<5: res.append((N,0,0));continue
        g=np.repeat(np.array(groups),n,0);two=lambda p,q:((R.random(N)<p)|(R.random(N)<q)).astype(float)
        b=two(g[:,1],g[:,1]);riv=[two(g[:,2],g[:,2]),two(g[:,3],g[:,3]),two(g[:,4],g[:,4]),two(g[:,5],g[:,5]),two(g[:,6],g[:,6])]
        iv=[((b-x).mean(),1.96*(b-x).std()/sqrt(N)) for x in riv];P=all(m-h>0 for m,h in iv);m,h=iv[int(np.argmax([x.mean() for x in riv]))]
        res.append((N,P,(not P) and m+h<.05))
    r=np.array(res,float);return r.mean(0)
for n,c,g in(('piece 1 does all the work (.5)',1000,[(1,.5,.5,0,.5,0,0)]),('piece 1 does all the work (.1), 20,000 candidates',20000,[(1,.1,.1,0,.1,0,0)]),('piece 1 beside any second text (.7)',1000,[(1,.7,.1,.1,.7,.1,.1)]),('control: truly needs both (.9 against .02)',1000,[(1,.9,.02,.02,.02,.02,.02)]),('control: truly needs both, weaker (.5 against .1)',1000,[(1,.5,.1,.1,.1,.1,.1)])):
    r=t5new(c,g);print(f'  {n}: {r[0]:.0f} survive, helps {r[1]:.2f}, stop {r[2]:.2f}')

print('=== T2 e) an address that knows nothing: chance .33, address .33, reading .37, 2,000 questions: stop %.2f, pass %.2f'%t2(.33,.37,.33,2000))
