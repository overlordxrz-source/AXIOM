# The final sentences of CHECK_ASTRA_25DEC_V3.md as conditions; intervals (low, high) in points on a coarse grid.
from itertools import product
W=[(-15,-3),(-15,20),(-3,2),(-3,8),(2,3),(2,8),(8,20)]
up=lambda i:i[0]>0; low=lambda i:i[1]<5; dn=lambda i:i[1]<0
def table(name,outs,args):
    c={k:0 for k in outs};n=multi=none=0
    for a in product(*args):
        t=[k for k in outs if outs[k](*a)];n+=1;multi+=len(t)>1;none+=not t
        for k in t:c[k]+=1
    print(f'{name}: {n} cases, two at once {multi}, none {none}, {c}')
def rest(*fs): return lambda *a:not any(f(*a) for f in fs)
# T1: b,f,d = far with dictionary, far alone, dictionary alone, each against its toughest rival; n = near - random
p=lambda b,f,d,n:up(b); s=lambda b,f,d,n:not up(b) and up(n) and low(b) and low(f) and low(d)
table('T1',{'pass':p,'stop':s,'undecided':rest(p,s)},[W]*4)
# T2: r = reading - chance, e = E
v=lambda r,e:not up(r); p=lambda r,e:up(r) and dn(e); s=lambda r,e:up(r) and up(e)
table('T2',{'no verdict':v,'pass':p,'stop':s,'undecided':rest(v,p,s)},[W]*2)
# T3 finding: a0=A-A0, c=A-C, f1,f2 = A - hand-made codes, p0=A+ - A0, pa=A+ - A; sv = all solving comparisons above 0
P=lambda a0,c,f1,f2,p0,pa,sv:up(a0) and up(c) and up(f1) and up(f2) and sv
S1=lambda a0,c,f1,f2,p0,pa,sv:up(p0) and up(pa) and not up(a0) and low(a0)
S2=lambda a0,c,f1,f2,p0,pa,sv:up(a0) and not up(c) and low(c)
S3=lambda a0,c,f1,f2,p0,pa,sv:up(a0) and any(not up(f) and low(f) for f in(f1,f2))
N=lambda a0,c,f1,f2,p0,pa,sv:not up(a0) and not up(p0)
S=lambda *a:S1(*a) or S2(*a) or S3(*a)
table('T3',{'pass':P,'stop':S,'no verdict':N,'undecided':rest(P,S,N)},[W]*6+[(True,False)])
# T5 first part: b = both pieces (two tries) against the toughest rival
p=lambda b:up(b); s=lambda b:not up(b) and low(b)
table('T5 first part',{'helps':p,'stop':s,'undecided':rest(p,s)},[W])
