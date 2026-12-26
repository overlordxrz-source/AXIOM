from sympy import *
t,z,p=symbols('t z p')
G=t*(1-t)/(1-t+t**2)*(p*(1-t)/8+(1-p)*t/4)
P=expand(simplify((1-t+t**2)*(G.subs(p,32*z)-z)))
print(collect(P,t)); print(simplify(P-((12*z-Rational(1,4))*t**3+(Rational(1,4)-17*z)*t**2+5*z*t-z)))
c=63280*z**3-4624*z**2+116*z-1
print(factor(discriminant(P,t)), simplify(discriminant(P,t)+z*c/16)); print(discriminant(c,z), real_roots(c)[0].n(15), len(real_roots(c)))
z0=real_roots(c)[0]; print('32z',(32*z0).n(12)); print('roots in t',Poly(P.subs(z,z0.n(40)),t).nroots(n=15,maxsteps=500))
print(G.subs({p:Rational(4,5),t:Rational(2,5)}), G.subs({p:1,t:Rational(1,3)}))
