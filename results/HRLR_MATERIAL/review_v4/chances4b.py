"""T4, corrected model (chances4.py gave swap and rerun separate kind effects, which made 'idle' and 'still' too hard; kept, superseded).
60 kinds x 4 pairs x 5 starts. q = share of answers that change by themselves at a rerun; kinds differ in q (sd 5), the SAME q for swap and rerun.
Extra shares caused by a swap differ between kinds (sd half of the share) and starts (sd a tenth). Interval over kinds and starts.
Confused solver: a strange address throws it off in 'upset' of the answers; it then lands anywhere: on the other method with 1/(M-1), on the predicted step with 1/S. It reads nothing.
Third = the same share after the address of a random third problem (size reviewer's must-change 6, not taken over)."""
import numpy as np
rng=np.random.default_rng(45); K,m,s,R=60,4,5,1500
def ex(p): 
    if p==0: return np.zeros((R,K,s))
    return np.clip(p*(1+.5*rng.normal(size=(R,K,1))+.1*rng.normal(size=(R,1,s))),0,1)
def run(tf=0,th=0,still=0,up=0,upn=0,q=.15,M=5,S=3,spare=0,control=True):
    Q=np.clip(q+.05*rng.normal(size=(R,K,1)),.0,1)*np.ones((R,K,s))
    obs=lambda p: rng.binomial(m,np.clip(p,0,1))/m*100
    def iv(a,b):
        d=obs(a)-obs(b); k=d.mean(2); st=d.mean(1); v=k.var(1,ddof=1)/K+np.maximum(0,st.var(1,ddof=1)/s-k.var(1,ddof=1)/K); w=2.0*v**.5; mm=k.mean(1)
        return mm-w>0,(mm-w<=0)&(mm+w<5),mm+w<5
    lf,ls=1/(M-1),1/S
    def follow(t,u,base='rerun'): t=ex(t); u=ex(u); return iv(t+(1-t)*(Q+(1-Q)*u)*lf, Q*lf if base=='rerun' else (Q+(1-Q)*u)*lf)
    def holds(t,u,base='rerun'): t=ex(t); u=ex(u); return iv(t+(1-t)*(Q+(1-Q)*u)*ls, Q*ls if base=='rerun' else (Q+(1-Q)*u)*ls)
    def change(t,u): t=ex(t); u=ex(u); return iv(t+(1-t)*(Q+(1-Q)*u), Q)
    f=follow(tf,up); h=holds(th,up); c1,c2,c3=change(tf,up),change(still,upn),change(th,up)
    e1,e2,e3=change(spare or tf,up),change(still,upn),change(th,up); ef=follow(spare or tf,up)[0]
    ok=control|f[0]; P=ok&f[0]&c2[2]&h[0]; L=ok&f[0]&c2[2]&h[1]
    quiet=~f[0]&~h[0]&c1[2]&c2[2]&c3[2]; I=quiet&~ef&e1[2]&e2[2]&e3[2]; Sp=quiet&ef; nov=~ok
    if not control: return f'no verdict={nov.mean():.0%}; at the same time idle={(nov&I).mean():.0%}, spare={(nov&Sp).mean():.0%}'
    Pr=P&follow(tf,up,'third')[0]&holds(th,up,'third')[0]
    return f'pass={P.mean():.0%} label={L.mean():.0%} idle={I.mean():.0%} spare={Sp.mean():.0%} undecided={(~P&~L&~I&~Sp).mean():.0%} | pass if a random third address must be beaten too={Pr.mean():.0%}'
for n,k in (('TRUE LAYER follows 40, holds 20, still exactly',dict(tf=.4,th=.2)),('  same, swap 2 changes 2 in 100',dict(tf=.4,th=.2,still=.02)),('  same, 5 in 100',dict(tf=.4,th=.2,still=.05)),
 ('  same, 10 in 100 (relatives that are no exact renamings)',dict(tf=.4,th=.2,still=.1)),('  same, reruns change 30',dict(tf=.4,th=.2,q=.3)),('  same, reruns change 5',dict(tf=.4,th=.2,q=.05)),('TRUE, WEAK follows 10, holds 5',dict(tf=.1,th=.05)),
 ('LABEL follows 40',dict(tf=.4)),('IDLE',dict()),('IDLE, reruns change 5',dict(q=.05)),('SPARE 40 when emptied',dict(spare=.4)),
 ('IDLE, control not followed',dict(control=False)),('SPARE, control not followed',dict(control=False,spare=.4)),
 *[(f'ONLY CONFUSED in {int(u*100)}, {M} methods, 1 of {S} steps',dict(up=u,M=M,S=S)) for u in (.2,.4) for M,S in ((3,2),(5,3),(10,3),(30,3),(30,10))],
 ('ONLY CONFUSED in 40, near address 2, 5 methods',dict(up=.4,upn=.02))): print(f'{n:62s}',run(**k))
