import numpy as np, itertools, math
from fractions import Fraction as F
m,L=8,6; M=m**L; ch=(M+1)/2
print('== A. Irwin-Hall: P(mean of n uniforms*2 < lim)')
def IH(x,n): # P(sum of n U(0,1) <= x), exact
    x=F(x).limit_denominator(10**6); return float(sum((-1)**k*math.comb(n,k)*(x-k)**n for k in range(int(x)+1))/math.factorial(n))
for n in (1,2,10,20,40): print(n, IH(F(35,100)*n,n))
print('== A2. power of 2b: true ratio c, cost=c*2U (every possibility c times as dear): P(mean<.7), n=40')
for c in (.5,.55,.6,.61,.62,.63,.65,.67,.7,.8): print(c, round(IH(F(7,20)/F(c).limit_denominator(1000)*40,40),4))
print('== B. dictionary order with prefix reuse, joins per chain')
j=sum(m**k for k in range(1,L+1))/M; print('joins per chain',j,'against 6 ->',j/L,'; against 5 (first part free) ->',(sum(m**k for k in range(2,L+1))/M)/(L-1))
print('== C. s fitting chains, random order: (M+1)/(s+1) over (M+1)/2'); print({s:round(2/(s+1),3) for s in (1,2,3,6)})
print('== D. giving up after B tries (uniform): mean steps/chance, solved share, steps per solved/chance')
for b in (.1,.25,.5,1): 
    B=int(b*M); e=(B*(B+1)/2+(M-B)*B)/M; print(b,round(e/ch,3),B/M,round(e/(B/M)/ch,3))
print('== E. payback, steps as in WIPE and calculations as in STRAT (1 per part applied, store, look-up; a check of the hit = n parts)')
for n in (4,6,8,10,12):
    N=8**n; H=8**(n//2); one=(N+1)/2; both=H+(H+1)/2
    for lab,o,b in (('steps',one,both),('calc, no reuse',one*n,H*(n/2+1)+(H+1)/2*(n/2+1)+n),('calc, one-way reuses prefixes',one*sum(8**k for k in range(1,n+1))/N,H*(n/2+1)+(H+1)/2*(n/2+1)+n),('calc, reuse, finder 10x dearer',one*sum(8**k for k in range(1,n+1))/N,10*(H*(n/2+1)+(H+1)/2*(n/2+1)+n))):
        print(n,lab,'one-way %.4g both %.4g ratio %.4f payback %.4g'%(o,b,b/o,1.372e9/(o-b)) if o>b else (n,lab,'no saving'))
