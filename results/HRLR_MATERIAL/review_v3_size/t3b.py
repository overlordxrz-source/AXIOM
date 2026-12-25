import numpy as np
from math import sqrt
from scipy.stats import t
from t3 import scores,iv
rng=np.random.default_rng(34)
des=(('turn','fields'),('split','both'))
print('A. FINDING, STOPS as written (any of the three), 5 starts, fields vary 10, starts 3. A+ = A trained with supplied pairs')
def out(mu,F,d,h,sf=.10,ss=.03,S=6000):   # arms A,A0,C,F1,F2,F12,A+
    X=scores(mu,[1,1,1,0,0,0,1],F,sf,ss,.10,.30,d,S=S); v=lambda a,b:iv(X[:,a]-X[:,b],h)
    a0,c,f1,f2,f3,p0,pa=v(0,1),v(0,2),v(0,3),v(0,4),v(0,5),v(6,1),v(6,0); up=lambda i:i[0]>0; low=lambda i:i[1]<.05
    P=up(a0)&up(c)&up(f1)&up(f2)&up(f3); S1=up(p0)&up(pa)&~up(a0)&low(a0); S2=up(a0)&~up(c)&low(c); S3=up(a0)&((~up(f1)&low(f1))|(~up(f2)&low(f2))|(~up(f3)&low(f3))); NV=~up(a0)&~up(p0)
    ST=(S1|S2|S3)&~P; return P.mean(),ST.mean(),(NV&~ST).mean(),(~P&~ST&~NV).mean()
cases={'demands useless: A=A0=C, A+ 20 better':[0,0,0,0,0,0,.20],'demands useless, A+ 35 better':[0,0,0,0,0,0,.35],'any training does it: A=C, both 15 over A0, 15 over hand-made':[.15,0,.15,0,0,0,.25],'learning unnecessary: A 15 over A0 and C, equal to F1+F2':[.15,0,0,0,0,.15,.25],'A truly 10 better than all':[.10,0,0,0,0,0,.20]}
for sf in(.10,.05):
    for n,mu in cases.items():
        for d,h in des:
            print(f'  fields vary {100*sf:2.0f} | {n} | {d}: '+' ; '.join(f'{F} fields pass %.2f stop %.2f no verdict %.2f undecided %.2f'%out(mu,F,d,h,sf=sf) for F in(8,12,20)),flush=True)
print('B. SOLVING with the lead that follows from finding: lead = finding lead x g (g = points a right relative is worth more than what a miss hands over; T1 measures it).')
print('   A finds half; what a miss hands over neither helps nor harms, so A is g/2 above nothing. The arms hand over different things on half of the questions, and there 28% disagree.')
def solve(L,g,N,F=8,S=20000,ss=.03,sf=.10,rivals=5,R=5):
    z=rng.standard_normal; q=.14/2/N
    # arms: A, rivals (first two trained), nothing. fields given or drawn: field part of finding x g
    J=rivals+2; mu=np.array([L*g]+[0]*rivals+[L*g-.5*g]); f=np.array([1]*(rivals+1)+[0])
    X=mu+f*z((S,J))*g*sf/sqrt(2*F)+np.array([1,1,1]+[0]*(rivals-2)+[0])*z((S,J))*g*ss/sqrt(R*F)+z((S,J))*np.sqrt(np.array([q]*(rivals+1)+[.14/N]))
    se=np.sqrt(2*q+g*g*(sf*sf/F+2*ss*ss/(R*F))); sn=np.sqrt(q+.14/N+g*g*(sf*sf/2/F+ss*ss/(R*F))); c=t.ppf(.975,F-1)
    r=(X[:,[0]]-X[:,1:-1]>c*se).all(1); n=X[:,0]-X[:,-1]>c*sn; return r.mean(),n.mean(),(r&n).mean()
for g in(.05,.10,.20):
    for L in(.05,.10,.15,.30):
        print(f'  a right relative worth {100*g:2.0f}, finding lead {100*L:2.0f} -> solving lead {100*L*g:4.1f}: '+' | '.join(f'{N} questions: all rivals %.2f, nothing %.2f, both %.2f'%solve(L,g,N) for N in(960,4000,20000)))
print('   literal reading: solving lead as large as the finding lead (5,10,15) and as noisy; pass in finding AND solving, 11 comparisons, treated as independent given A:')
for sf in(.05,.10):
    for d,h in des:
        r=[]
        for F in(8,12):
            for L in(.05,.10,.15):
                X=scores([L,0,0,0,0,0],[1,1,1,0,0,0],F,sf,.03,.10,.30,d); a=np.array([iv(X[:,0]-X[:,j],h)[0]>0 for j in range(1,6)]).all(0)
                Y=scores([L,0,0,0,0,0,0],[1,1,1,0,0,0,0],F,sf,.03,.10,.28,d); b=np.array([iv(Y[:,0]-Y[:,j],h)[0]>0 for j in range(1,7)]).all(0); r.append((a&b).mean())
        print(f'   fields vary {100*sf:2.0f}, {d}: 8 fields %.2f | %.2f | %.2f ; 12 fields %.2f | %.2f | %.2f'%tuple(r))
