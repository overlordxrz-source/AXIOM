"""Post hoc check on arXiv:2402.09842, (119) and (120), after manual review."""
import sympy as s
t=s.Symbol('t',real=True)
x,y=s.symbols('x y',real=True)
r2=x*x+(y-1)**2
inv=x*(y-1)/r2**2
f=x**3-3*x*(y-1)**2
g=3*x*x*(y-1)-(y-1)**3
assert s.expand(f)==-3*x+6*x*y+x**3-3*x*y**2
assert s.expand(g)==1-3*y-3*x**2+3*y**2+3*x**2*y-y**3
assert s.cancel(inv.diff(x)*f+inv.diff(y)*g)==0
target=1+2*s.I
old=s.I+2/s.sqrt(1-8*t)
new=s.I+(1+s.I)/s.sqrt(1-4*s.I*t)
for label,z in [('printed',old),('corrected',new)]:
    z0=z.subs(t,0)
    residual=s.simplify(z.diff(t)-(z-s.I)**3)
    level=inv.subs({x:s.re(z0),y:s.im(z0)})
    print(label,'start',z0,'residual',residual,'level',level)
    assert residual==0
    assert (z0==target)==(label=='corrected')
    assert level==(s.Rational(1,4) if label=='corrected' else 0)
print('PASS')
