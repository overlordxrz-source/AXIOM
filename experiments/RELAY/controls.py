import sympy as s
from maps import x,transport,direct,predict,degree
from read import parse,Skip

for f in (r'2\frac{dz}{dt}=2z(1-z)',r'\frac{dz}{dt}=z-z^2'):
    try:
        g=parse(f)
    except Skip as exc:
        assert 'z(' in f and str(exc)=='function'
    else:
        assert s.cancel(g-x*(1-x))==0
assert parse(r'\frac{dz}{dt}=\frac{1}{z}')==1/x
for bad in (r'\frac{dz}{dt}=2\,3z',r'\frac{dz}{dt}=2@+1',r'\frac{dz}{dt}=a^02',
            r'\frac{dz}{dt}=t',r'\frac{dz}{dt}=\sin z',r'\frac{dz}{dt}=z=1',
            r'\frac{dz}{dt}=z/2z',r'\frac{dz}{dt}=z^0'):
    try:
        parse(bad)
    except Skip:
        continue
    raise AssertionError(bad)

for f,want,d in [(x,'exp',1),(x-x**2,'exp',1),(x**3-x,'exp',2),
                 (x**2,'line',1),(1/x,'line',2),(1+x**2,'nonconstant',None),
                 (x**2*(1-x),'multiplicity',None),((x+1)/x,'polynomial',None)]:
    k,h,c=transport(f)
    print(f,k,h,c)
    assert k==want
    if h is None:
        continue
    assert degree(h)==d
    y=predict(k,h,c,3)
    assert y==direct(f,3)
    assert y!=direct(f+1,3)
    assert s.cancel(f*(h+x).diff(x)-(c*(h+x) if k=='exp' else 1))!=0 or f==x
a=s.Symbol('a0')
assert transport(x*(x-1)*(x-a))[0]=='ratios'
print('PASS')
