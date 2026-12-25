"""T4: 60 kinds x 4 pairs x 5 starts. An answer changes by itself in a share q when the same problem is run again; then it lands on one of M-1 other methods.
true_f = share in which the solver really takes over the other method; true_h = really shows the predicted step (one of S other steps); upset(far) = share in which a strange address only confuses the solver, so that it answers something else at random.
A swap inside one build brings an address that is near (upset_near). Kinds differ by 5 points, starts by 2.
Both readings: STILL = upper end under 5 (may lie above 0) / 'below 5' as defined (not above 0). Emptied word address: same values, or follow_e for a spare."""
import numpy as np
rng=np.random.default_rng(44)
def run(true_f=0,true_h=0,still=0,upset=0,upset_near=0,q=.15,M=5,S=3,follow_e=None,upset_e=None,control=True,K=60,m=4,s=5,R=2000,third=False):
    def share(p,tk=5,ts=2):       # observed share of answers per kind, averaged over starts, and its start noise
        p=np.clip(p+rng.normal(0,tk/100,(R,K,1))*(p>0)*(p<1)+0*p,0,1); y=rng.binomial(m,np.broadcast_to(p,(R,K,s)))/m*100
        return y
    def diff(p1,p0):
        d=share(p1)-share(p0)+rng.normal(0,2,(R,1,s))*(p1!=p0)
        k=d.mean(2); st=d.mean(1); v=k.var(1,ddof=1)/K+np.maximum(0,st.var(1,ddof=1)/s-k.var(1,ddof=1)/K)
        w=2.1*v**.5; mm=k.mean(1); return mm,mm-w>0,(mm-w<=0)&(mm+w<5),mm+w<5
    luckF,luckS=q/(M-1),q/S
    f=diff(true_f+(1-true_f)*(luckF+upset/(M-1)),luckF)
    ch=lambda t,u: t+(1-t)*(q+(1-q)*u)
    h=diff(true_h+(1-true_h)*(luckS+upset/S),luckS)
    c2=diff(ch(still,upset_near),q); c1=diff(ch(true_f,upset),q); c3=diff(ch(true_h,upset),q)
    fe=true_f if follow_e is None else follow_e
    e=[diff(ch(fe,upset),q)[3],diff(ch(still,upset_near),q)[3],diff(ch(true_h,upset),q)[3]]; ef=diff(fe+(1-fe)*(luckF+upset/(M-1)),luckF)[1]
    out={}
    for name,S2 in (('A',c2[3]),('B',c2[2])):
        ok=control|f[1]
        P=ok&f[1]&S2&h[1]; L=ok&f[1]&S2&h[2]; idle=~f[1]&~h[1]&c1[3]&c2[3]&c3[3]
        I=control&idle&e[0]&e[1]&e[2]&~ef; Sp=control&idle&ef
        out[name]=f'pass={P.mean():.0%} label={L.mean():.0%} idle={I.mean():.0%} spare={Sp.mean():.0%} undecided={(ok&~P&~L&~I&~Sp).mean():.0%}'
    if third:   # follows and holds measured against the address of a random third problem (same confusion, no aim)
        f3=diff(true_f+(1-true_f)*(luckF+upset/(M-1)),luckF+upset/(M-1)); h3=diff(true_h+(1-true_h)*(luckS+upset/S),luckS+upset/S)
        out['A, repaired']=f'pass={(f[1]&f3[1]&c2[3]&h[1]&h3[1]).mean():.0%}'
    return out
for n,k in (('TRUE LAYER: follows 40, holds 20, still exactly',dict(true_f=.4,true_h=.2)),('TRUE LAYER, 2 in 100 change in swap 2 (relatives are no exact renamings)',dict(true_f=.4,true_h=.2,still=.02)),
  ('TRUE LAYER, 5 in 100 change in swap 2',dict(true_f=.4,true_h=.2,still=.05)),('TRUE LAYER, answers change by themselves in 30',dict(true_f=.4,true_h=.2,q=.3)),
  ('TRUE BUT WEAK: follows 10, holds 5',dict(true_f=.1,true_h=.05)),
  ('LABEL ONLY: follows 40, holds 0',dict(true_f=.4)),('IDLE: nothing',dict()),('SPARE: follows 40 only when emptied',dict(follow_e=.4)),
  ('ONLY CONFUSED by a strange address in 10 of 100, no aim',dict(upset=.1)),('ONLY CONFUSED in 20 of 100',dict(upset=.2)),('ONLY CONFUSED in 40 of 100',dict(upset=.4)),
  ('ONLY CONFUSED in 40, near address 3',dict(upset=.4,upset_near=.03))):
    print(n); [print(f'    reading {a}: {v}') for a,v in run(third=True,**k).items()]
