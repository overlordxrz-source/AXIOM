"""Rational changes of state for scalar autonomous ODEs. No text evaluation."""
from functools import reduce
from math import gcd,lcm
import sympy as s
x=s.Symbol('x')


def degree(h):
    return int(max(s.degree(a,x) for a in s.cancel(h).as_numer_denom()))


def transport(f):
    """Return law, map, rate or a reason for exclusion. f is nonzero."""
    p,q=s.cancel(1/f,x).as_numer_denom()
    assert p!=0 and q!=0
    d=s.gcd(q,q.diff(x),x)
    bound=int(s.degree(d,x)+max(0,s.degree(p,x)-s.degree(q,x)+1))
    u=s.symbols('u0:'+str(bound+1),cls=s.Dummy)
    n=sum(v*x**i for i,v in enumerate(u))
    equations=s.Poly((n.diff(x)*d-n*d.diff(x))*q-p*d**2,x).all_coeffs()
    sol=s.linsolve(equations,u)
    if sol:
        h=s.cancel(n.subs(dict(zip(u,next(iter(sol))))).subs(dict.fromkeys(u,0))/d)
        assert s.cancel(h.diff(x)*f-1)==0
        return 'line',h,s.Integer(1)
    if s.degree(p,x)>=s.degree(q,x):
        return 'polynomial',None,None
    if s.degree(d,x)>0:
        return 'multiplicity',None,None
    factors=[]
    residues=[]
    for g,m in s.factor_list(q,x)[1]:
        if not g.has(x):
            continue
        assert m==1
        # The residue is constant on roots of g iff p mod g is
        # a scalar multiple of q' mod g over the coefficient field.
        a=s.rem(p,g,x)
        b=s.rem(q.diff(x),g,x)
        t=s.cancel(a/b)
        if t.has(x):
            return 'nonconstant',None,None
        factors.append(g)
        residues.append(t)
    ratios=[s.cancel(t/residues[0]) for t in residues]
    if not all(v.is_Rational for v in ratios):
        return 'ratios',None,None
    scale=lcm(*(int(v.q) for v in ratios))
    powers=[int(v*scale) for v in ratios]
    assert reduce(gcd,powers)==1
    h=s.cancel(s.prod(g**e for g,e in zip(factors,powers)))
    rate=s.cancel(scale/residues[0])
    assert rate!=0 and s.cancel(h.diff(x)*f-rate*h)==0
    return 'exp',h,rate


def mul(a,b,n):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(n+1)]


def compose(poly,a,n):
    out=[0]*(n+1)
    for k in s.Poly(poly,x).all_coeffs():
        out=mul(out,a,n)
        out[0]+=k
    return out


def predict(kind,h,rate,start):
    """Only the transported coordinate and donor law, no access to f."""
    n,d=h.as_numer_denom()
    y0=h.subs(x,start)
    slope=h.diff(x).subs(x,start)*d.subs(x,start)
    target=([y0,1,0,0,0,0] if kind=='line' else
            [y0*rate**k/s.factorial(k) for k in range(6)])
    a=[start]
    for k in range(1,6):
        a.append(0)
        err=compose(n,a,k)[k]-mul(target,compose(d,a,k),k)[k]
        a[k]=-err/slope
    return a[1:]


def direct(f,start):
    """Repeated time derivatives using the original vector field alone."""
    g=x
    values=[]
    for k in range(1,6):
        g=s.cancel(f*g.diff(x))
        values.append(g.subs(x,start)/s.factorial(k))
    return values
