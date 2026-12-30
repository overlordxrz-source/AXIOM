from extract import parse,Skip
from find import check,mask,blind,solve
import sympy as s

cases=[
 (r'\begin{array}[]{cc}\dot{x}&=&f y\\\dot{y}&=&-f x\end{array}',2),
 (r'\dot q=p,\quad\dot p=q^2-q',3),
 (r'\dot x=y-x,\quad\dot y=-x-y',5),
 (r'\dot{x}=yz,\dot{y}=-xz,\dot{z}=xy',2),
 (r'\frac{dx}{dt}=\frac{1}{2}y,\quad\frac{dy}{dt}=-x^3',4),
 (r"\dot{x}=x+y,\dot{y}=-x-y",1)]
for text,want in cases:
    X,F=parse(text)
    row=check(X,F)
    assert row['degree']==want,row
    G,sign=mask(X,F)
    G2,sign2=mask(X,F[:-1]+[-F[-1]])
    assert G==G2 and sign==-sign2
    print(row['F'],want,row['invariants'])
    if len(X)==2:
        for i in [0,1]:
            missing=F.copy()
            missing[i]=s.Symbol('fresh')
            assert solve(X,missing)[0]==5
for text in [r'\dot{x}=y,\dot{y}=-x+\sin(t)',r'a+\dot x=y,\dot y=x',
             r'\dot{x}=y,\dot{x}=x',r'\dot{x}=y,\dot{y}=x,\dot{z}=',
             r'\dot{x}=y,\dot{y}=2y',r'\dot{x}=y,\dot{y}=\frac{x}{y}']:
    try:
        parse(text)
    except Skip:
        continue
    raise AssertionError(text)
print('PASS')
