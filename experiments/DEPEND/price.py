"""Exact first-use orders versus polynomial support of the solution."""
import sympy as s
t,y=s.symbols('t y')
u,v=s.symbols('u0:7'),s.symbols('v0:7')
a,b=u[0],v[0]
n=5


def check(name,F,y0,a0,b0,want):
    initial={t:0,y:y0,a:a0,b:b0}

    def total(g):
        return s.expand(g.diff(t)+g.diff(y)*F+
               sum((k+1)*w[k+1]*g.diff(w[k]) for w in (u,v) for k in range(n)))
    def series(g,order):
        for k in range(order+1):
            yield s.expand(g.xreplace(initial)/s.factorial(k))
            if k<order:
                g=total(g)
    prices=[]
    for w in (u,v):
        terms=series(F.diff(w[0]),n-2)
        delay=next((k for k,p in enumerate(terms) if p!=0),n-1)
        prices.append(n-1-delay)
    # Independent coefficient matching y'=F after substituting generic inputs.
    forcing={w[0]:initial[w[0]]+sum(w[i]*t**i for i in range(1,n)) for w in (u,v)}
    path=s.Integer(y0)
    for k in range(1,n+1):
        p=s.Poly(F.xreplace({**forcing,y:path}),t)
        path+=t**k*p.nth(k-1)/k
    assert path.expand()==sum(z*t**i for i,z in enumerate(series(y,n))).expand()
    for w,price in zip((u,v),prices):
        for k in range(1,n):
            appears=path.diff(w[k]).expand()!=0
            assert appears==(k<=price)
            if appears:
                assert s.Poly(path.diff(w[k]),t).terms()[-1][0][0]==k+n-price
    assert prices==want
    print(name,prices,'cost',sum(prices))


if __name__=='__main__':
    check('active',a-y,1,2,0,[4,0])
    check('absent',1+y,0,0,0,[0,0])
    check('cancelled',(y-t)*a+1,0,2,1,[0,0])
    check('delayed',t**2*a+b,0,1,1,[2,4])
    check('frozen trap',a**2,0,0,0,[3,0])
    check('interaction',a*b,0,0,0,[3,3])
    check('state delay',y*a+b,0,2,1,[3,4])
    check('invisible through five',a*t**4,0,1,0,[0,0])
    print('PASS')
