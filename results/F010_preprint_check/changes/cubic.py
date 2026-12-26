import sympy as sp
t,z,p=sp.symbols('t z p')
G=t*(1-t)/(1-t+t**2)*(p*(1-t)/8+(1-p)*t/4)
num=sp.expand(t*(1-t)*(p*(1-t)/8+(1-p)*t/4)-z*(1-t+t**2)).subs(p,32*z)
print('cubic in t:',sp.Poly(sp.expand(num),t))
d=sp.factor(sp.discriminant(sp.expand(num),t)); print('disc in t:',d)
q=63280*z**3-4624*z**2+116*z-1
print('disc of stated cubic (neg => one real root):',sp.discriminant(q,z), 'real roots:',sp.Poly(q,z).count_roots())
print('division of disc by stated cubic:',sp.div(sp.expand(sp.discriminant(sp.expand(num),t)),q,z))
r=sp.Poly(q,z).nroots(n=30); print(r)
z0=[x for x in r if abs(sp.im(x))<1e-20][0]; p0=32*z0
print('z0',z0,'p0',p0,'(1-p0)/16',(1-p0)/16,'1/40',1/40,'1/36',1/36)
gg=sp.numer(sp.together(sp.diff(G.subs(p,p0),t)))
for s in sp.Poly(sp.expand(gg),t).nroots(n=20): print('crit t',s, 'G-z0', sp.N(G.subs(p,p0).subs(t,s)-z0,15))
print('dG/dp factor',sp.factor(sp.diff(G,p)))
# derivation of G by elimination
al,be=sp.symbols('al be')
a=1-8*z/(p*t); b=4*z/((1-p)*(1-t))
sec=p*a*(1-t)/8+(1-p)*(1-b)*t/4
print('elim check',sp.simplify(sp.solve(sp.Eq(sec,z),z)[0]-G))
