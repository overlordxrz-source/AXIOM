"""T2 and T3. Shares in points per 100; normal approximations at the level of kinds."""
import numpy as np
rng=np.random.default_rng(23); Z=1.98
# ---------- T2: 60 kinds x 10 questions, 8 of 10 with a true one. Kind-level spread 20 points in every way's share; question noise binomial, .5 shared between ways
def T2(read,addr,hand=(),c=8,K=60,m=8,R=20000,tk=20,rho=.5):
    W=[read,addr,*hand]; q=[w/100*(1-w/100) for w in W]
    g=rng.normal(size=(R,K,1)); common_k=rng.normal(size=(R,K,1))
    y=np.stack([W[i]+tk*(rho**.5*common_k[...,0]+(1-rho)**.5*rng.normal(size=(R,K)))+100*(q[i]/m)**.5*(rho**.5*g[...,0]+(1-rho)**.5*rng.normal(size=(R,K))) for i in range(len(W))],-1)
    def iv(d): s=d.std(1,ddof=1)/K**.5; return d.mean(1)-Z*s,d.mean(1)+Z*s
    nov=~(iv(y[...,0]-c)[0]>=20); lo,hi=iv((y[...,1]-c)-.8*(y[...,0]-c)); a50=iv(y[...,1])[0]>50
    hb=np.zeros(R,bool)
    for j in range(len(hand)): hb|=iv(y[...,2+j]-y[...,1])[0]>0
    p=~nov&(hi<0); s=~nov&(lo>0)&a50&~hb; hw=~nov&(lo>0)&hb
    return f'pass={p.mean():.0%} stop={s.mean():.0%} no verdict={nov.mean():.0%} undecided={(~nov&~p&~s).mean():.0%} (of it: hand-made address wins {hw.mean():.0%})'
print('T2, chance 8')
for n,a in (('ROOM IS THERE: reader 81, address 26 (published)',(81,26)),('ROOM: reader 60, address 35',(60,35)),('ROOM, weak reader 40, address 20',(40,20)),('ROOM, weak reader 32, address 15',(32,15)),
  ('NO ROOM: reader 70, address 70, three hand-made at 60',(70,70,(60,60,60))),('NO ROOM: reader 70, address 70, hand-made at 70 each',(70,70,(70,70,70))),
  ('NO ROOM: reader 70, address 64 (nine tenths)',(70,64,(50,50,50))),('NO ROOM: reader 55, address 55',(55,55,(45,45,45))),('NO ROOM: reader 48, address 48',(48,48,(40,40,40))),
  ('BUILD WINS: reader 70, address 70, one hand-made at 85',(70,70,(85,60,60))),('BUILD WINS: reader 60, address 60, hand-made 90',(60,60,(90,60,60)))): print(f'  {n:62s}',T2(*a))
# ---------- T3
def T3(A0,T,C,H,A,Ap,W=8,sol=6,a80=False,K=200,m=8,R=3000,tau=15,s=5,starts=40,ans=5,tau_sol=10,rand=None):
    """finding: each arm = value + kind effect (tau/sqrt2) + question noise + start noise (s, 5 starts x 8 left-out fields).
    solving: gain of A's relative over nothing = sol, over a random example = rand. Interval adds kinds and starts."""
    L=np.array([A,A0,T,C,*H,Ap,W],float); tr=np.array([1,1,0,1,*[0]*len(H),1,0]); n=len(L)
    sd=np.sqrt(np.clip(L/100*(1-L/100),.03,None)*(1-.4)/m)*100
    y=L+rng.normal(size=(R,K,n))*np.sqrt(tau**2/2+sd**2); e=rng.normal(0,s/starts**.5,(R,n))*tr
    def c(i,j):
        d=y[:,:,i]-y[:,:,j]; v=d.var(1,ddof=1)/K+(tr[i]+tr[j])*s**2/starts; mm=d.mean(1)+e[:,i]-e[:,j]; w=1.98*v**.5
        return mm-w>0,(mm-w<=0)&(mm+w<5)
    h=len(H); U=lambda i,j:c(i,j)[0]; B=lambda i,j:c(i,j)[1]
    allb=np.stack([U(0,j) for j in range(1,4+h)]).all(0)
    ss=np.sqrt((2*(.165/ans+.0225)/m*1e4+tau_sol**2)/K); g=rng.normal(sol,ss,R)-1.98*ss>0
    r=np.ones(R,bool) if rand is None else rng.normal(rand,ss,R)-1.98*ss>0
    P=4+h; df=U(P,1)&U(P,0)&U(P,P+1)&B(0,1); a=U(0,1)
    st2,st3,st4=a&B(0,3),a&B(0,2),a&np.stack([B(0,4+k) for k in range(h)]).any(0)
    nb=~a&~U(P,1)
    o=dict(PASS=allb&g,map_only=allb&~g,demands_fail=df,any_second=st2,ready_made=st3,learning_unnec=st4,neither_beats_A0=nb)
    und=~np.stack(list(o.values())).any(0); o['undecided']=und
    if rand is not None: o['PASS_if_random_example_must_be_beaten_too']=allb&g&r
    return ' '.join(f'{k}={v.mean():.0%}' for k,v in o.items())
print('T3, 200 kinds x 8, 8 fields, 5 starts per field, starts differ by 5, kinds by 15; six rivals: A0, ready-made, C, F1, F2, F1+F2')
for n,k in (
 ('USEFUL lead 15 over all six; relative worth 10, right one handed over in 60%: +6',dict(A0=40,T=40,C=40,H=(40,40,40),A=55,Ap=65,sol=6,rand=6)),
 ('USEFUL lead 10 over all',dict(A0=45,T=45,C=45,H=(45,45,45),A=55,Ap=65,sol=6,rand=6)),
 ('USEFUL lead 5 over all',dict(A0=50,T=50,C=50,H=(50,50,50),A=55,Ap=65,sol=6,rand=6)),
 ('USEFUL lead 15, but only the FIRST of the list is handed over, right in 25%: +2.5',dict(A0=40,T=40,C=40,H=(40,40,40),A=55,Ap=65,sol=2.5,rand=2.5)),
 ('USEFUL lead 15, but the ready-made address equals A',dict(A0=40,T=55,C=40,H=(40,40,40),A=55,Ap=65,sol=6,rand=6)),
 ('USELESS IN SOLVING: lead 15, any example gives +5, a found relative nothing more',dict(A0=40,T=40,C=40,H=(40,40,40),A=55,Ap=65,sol=5,rand=0)),
 ('USELESS: demands add nothing, pairs do (+20)',dict(A0=40,T=45,C=40,H=(40,40,40),A=40,Ap=60,sol=5,rand=0)),
 ('USELESS: any second training +10',dict(A0=40,T=40,C=50,H=(40,40,40),A=50,Ap=60,sol=5,rand=0)),
 ('USELESS: all trained arms equal, pairs too',dict(A0=40,T=45,C=40,H=(40,40,40),A=40,Ap=40,sol=5,rand=0)),
 ('NOBODY FINDS ANYTHING: lot = 7; A, C and codes at the lot, A0 and ready-made at 2 (drawn to look-alikes), pairs 7',dict(A0=2,T=2,C=7,H=(7,7,7),A=7,Ap=7,W=7,sol=0,rand=0)),
 ('NEAR CHANCE: lot 7; A0 5, ready-made 11, C 7, codes 10, A 10',dict(A0=5,T=11,C=7,H=(10,10,10),A=10,Ap=12,W=7,sol=0,rand=0)),
 ): print(f'  {n}\n      ',T3(**k))
