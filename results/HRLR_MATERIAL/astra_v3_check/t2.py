import numpy as np
from math import sqrt
from scipy.stats import norm
from scipy.integrate import quad
rng=np.random.default_rng(7)
print('A. rule "take the one with the fewest shared words"; false relatives always share more than the true one (text, section 7 row 5)')
for nf,nr in((9,0),(5,4),(3,6)):
    # random items: same distribution of shared words as the far relative (matched) or even fewer
    for nm,mu in(('random ones share as few as the far one',0.),('random ones share fewer still',-1.)):
        w=0;N=40000
        far=rng.normal(0,1,N); r=rng.normal(mu,1,(N,nr)) if nr else np.full((N,1),9e9)
        print(f'  {nf} false, {nr} random, {nm}: right {np.mean(far<r.min(1)):.2f}, chance {1/(nf+nr+1):.2f}')
        if nr==0:break
print('B. raw ratio address : reading against the ratio of what each finds beyond chance')
for c,a,r in((.10,.10,.11),(.33,.33,.41),(.35,.42,.50),(.07,.26,.81),(.10,.50,.60)):
    print(f'  chance {c:.2f} address {a:.2f} reading {r:.2f}: raw {a/r:.2f}, beyond chance {(a-c)/(r-c):.2f}')
print('C. the same two instruments, first 10 of pools of different size (scores normal, true one higher by d)')
from scipy.stats import binom
def rec(d,P,k): return quad(lambda x:norm.pdf(x-d)*binom.cdf(k-1,P-1,norm.sf(x)),-8,12,limit=200)[0]
for P in(30,150,1000,10000,100000):
    a,r=rec(2.0,P,10),rec(3.5,P,10);c=10/P
    print(f'  pool {P:6d}: address {a:.2f} reading {r:.2f} raw {a/r:.2f} beyond chance {(a-c)/(r-c):.2f}')
print('D. rule in the text, both verdicts true at once? chance .35 (first 10 of 28), address .35 and reading .36, n questions, independent')
for n in(400,2000):
    A=rng.binomial(n,.35,20000)/n;R=rng.binomial(n,.36,20000)/n
    lr=np.log(A/R);h=1.96*np.sqrt((1-A)/(A*n)+(1-R)/(R*n))
    stop=lr-h>np.log(.8); fail=R-1.96*np.sqrt(R*(1-R)/n)<=.35
    print(f'  n {n}: stop {stop.mean():.2f}, stop although reading is not shown above chance {(stop&fail).mean():.2f}')
