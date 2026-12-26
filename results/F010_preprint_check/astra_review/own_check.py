# my own check of Astra's replacement for the end of the proof of Proposition 5.3 and of the statements in changes 5 and 13
from sympy import *
t,p,z=symbols('t p z',positive=True); R=Rational
G=t*(1-t)/(1-t+t**2)*(p*(1-t)/8+(1-p)*t/4)
print('G_{4/5}(2/5) =',G.subs({p:R(4,5),t:R(2,5)}),'> 1/40:',G.subs({p:R(4,5),t:R(2,5)})>R(1,40))
print('G_1(1/3) =',simplify(G.subs({p:1,t:R(1,3)})),' coefficient of p:',factor(diff(G,p)))
q=expand(simplify((1-t+t**2)*(G.subs(p,32*z)-z))); print('polynomial identity:',expand(q-((12*z-R(1,4))*t**3+(R(1,4)-17*z)*t**2+5*z*t-z))==0)
c=63280*z**3-4624*z**2+116*z-1
print('discriminant in t:',expand(discriminant(q,t)+z*c/16)==0,' discriminant of cubic:',discriminant(c,z)); print('root:',[r.evalf(20) for r in Poly(c,z).nroots(20) if abs(im(r))<1e-15])
print('altered constant must fail:',expand(discriminant(q,t)+z*(c-1)/16)==0)
from fractions import Fraction as F
# linear target against insertion, K=n-1: same leaf cost; K=0,n=2: different
lam=[F(1,2**(i+1)) for i in range(1,8)]
print('n=2,K=0: linear radius',sum(lam[:2])/2,' insertion U(2)',(1-F(1,4))/(6-1))
U=lambda m:(1-F(1,2**m))/(6-F(4,2**m)); Us=lambda m:(1-F(1,2**m))/8
sK=lambda K:F(2**K//3)
bad=0; best=0
for n in range(2,70):
  for K in range(1,n):
    for V in (U,Us):
      A=1/(2**K/V(n-K)+sK(K)/V(1)); N=V(n-K)/2**K; s=1-A/N
      if (s>0)!=(K>=2): bad+=1
      if V is Us:
        u=2*(1-F(1,2**(n-K))); v=sK(K)/2**K; bad+= s!=u*v/(1+u*v) or s>=F(2,5); best=max(best,s)
      else: bad+= s>=F(4,13)
print('violations n<70:',bad,' largest saving, random slot:',float(best))
