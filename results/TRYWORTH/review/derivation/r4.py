import numpy as np, math
from math import log, sqrt
exec(open('r3.py').read().split("print('B3.")[1].split("print(f'   pooled")[0].split("\n",1)[1])
print(f'pooled J/D {(JA+JB)/(DA+DB):.3f}; J_A/D_A {JA/DA:.3f} J_B/D_B {JB/DB:.3f} mean {(JA/DA+JB/DB)/2:.3f}')
s=np.array([[fw(P,0.,A,3000)-sum(R[i]*fw(P,log(RA[i]/RB[i]),A,3000) for i in (0,1)) for P,R in ((PA,RA),(PB,RB))] for A in np.linspace(12,24,241)])
print('averaged over 241 bars from 12 to 24 (overshoot washed out): saved A %.3f, B %.3f, mean %.3f'%(*s.mean(0),s.mean()))
ph=lambda x: math.exp(-x*x/2)/sqrt(2*math.pi); Ph=lambda x:.5*(1+math.erf(x/sqrt(2)))
G=lambda mu,v: mu*Ph(mu/sqrt(v))+sqrt(v)*ph(mu/sqrt(v))
def L(mu,s2,V): return G(mu,s2)-G(mu,max(s2-V,1e-300))
print('loss saved by the relation after n tries, s2=1 t2=.5 noise 1; real tries (b2=0) and rehearsal (b2=.5)')
for mu in (0.,1.5,2.5):
    for b2 in (0.,.5):
        o=[]
        for n in (0,1,2,5,10,100,10**6):
            P=1/(b2+1/n) if n else 0.; o.append(round(L(mu,1,1/(1+P))-L(mu,1,1/(2+P)),6))
        print(f'  mean {mu} b2 {b2}: n=0,1,2,5,10,100,1e6',o)
print('least total cost (price c per rehearsal + loss) without and with the relation, mean 0, b2=.5, noise 1')
for c in (.03,.01,.003,.001,.0001):
    f=lambda k:min((c*n+L(0.,1,1/(k+(1/(.5+1/n) if n else 0.))),n) for n in range(0,3000)); a,b=f(1),f(2); n=a[1]; u=.5+1/n if n else math.inf; U=u/(1+u) if n else 1.; w=1/(U-.5)-n if U>.5+1e-12 else math.inf
    print(f'  c={c}: alone {a[0]:.4f} (n={n}), with {b[0]:.4f} (n={b[1]}), highest price worth paying {a[0]-b[0]:.4f}; rule "worth in tries x price" with {n} in hand: {w*c:.4f}')
