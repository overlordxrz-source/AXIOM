# NOTE: the outcome tables at the end of this file test a first wording of the repairs; the final wording is tested in rules.py
from itertools import product
print('T3 solving. nothing 45, random 45, false relative 35, far relative 45: T1 stops (far lead over toughest rival 0)')
f=lambda share:45*share+35*(1-share)
print(f'  A hands over the far one in 80%, A0 in 20%: A {f(.8):.0f}, A0 {f(.2):.0f}, nothing 45 -> A beats A0 by {f(.8)-f(.2):.0f} and is {45-f(.8):.0f} worse than handing over nothing')
print('  far relative: +30 for a recognisable fifth of the problems, -7.5 for the rest: mean',.2*30-.8*7.5,'; handed over only to that fifth:',.2*30)
print('T4. solver kinds x swaps. A problem has a method m and a role r (which quantity goes where); answer = (m,r). word address w and build address b each hold (m,r)')
kinds={'idle: reads words only':lambda w,b:w,'backup: words, build only if words are empty':lambda w,b:w if w else b,
 'one-bit: method from build address, role from words':lambda w,b:(b[0] if b else 0,w[1] if w else 0),'carries method and role':lambda w,b:b if b else w}
for k,s in kinds.items():
    me=(0,0); other=(1,0); samebuild=(0,0); role=(0,1)
    r={'other method: method follows':s(me,other)[0]==1,'same build, other field: still':s(me,samebuild)==s(me,me),'same method, roles exchanged: role follows':s(me,role)==(0,1),'nothing moves':s(me,other)==s(me,me),'moves once words are emptied':s(None,other)!=s(None,me)}
    print(f'  {k:52s}',{a:('yes' if b else 'no') for a,b in r.items()})
print('T5. one try with each single piece, solved if either is right (1-(1-q)^2), against the better single piece q')
for q in(.5,.3,.1,.05):print(f'  single {q:.2f} -> either {1-(1-q)**2:.4f}')
print('  a problem solved 30% of the time whatever is handed over survives the picking "both right, each alone wrong" with')
for n,need in((1,1),(3,2),(5,3)):
    from math import comb
    b=sum(comb(n,j)*.3**j*.7**(n-j) for j in range(need,n+1)); print(f'    {n} runs, both right at least {need}, each alone never: {b*.7**(2*n):.4f}')

# ---- are the outcomes disjoint, complete, reachable? intervals on a coarse grid, in points
V=(-15,-3,2,8,20); I=[(a,b) for a in V for b in V if a<b]; up=lambda i:i[0]>0; low=lambda i:i[1]<5; dn=lambda i:i[1]<0
def table(name,outs,args):
    n=0;c={};multi=0;none=0
    for a in product(*args):
        t=[k for k,f in outs.items() if f(*a)]; n+=1; multi+=len(t)>1; none+=len(t)==0
        for k in t:c[k]=c.get(k,0)+1
    print(f'{name}: {n} cases, two outcomes at once {multi}, none {none},',{k:c.get(k,0) for k in outs})
B=(True,False)
# T1: b,f,d = lead of bundle, far alone, dictionary alone over its toughest rival (pass needs all three rivals = toughest one above 0)
p=lambda b,f,d,n:up(b); s=lambda b,f,d,n:not up(b) and up(n) and low(b) and low(f) and low(d)
table('T1 repaired',{'pass':p,'stop':s,'undecided':lambda *a:not p(*a) and not s(*a)},[I]*4)
# T2: r = reading minus chance; g = address - chance - .8(reading-chance); text: q = where ratio lies
p=lambda r,g:up(r) and dn(g); s=lambda r,g:up(r) and up(g)
table('T2 repaired',{'pass':p,'stop':s,'no verdict (reading not above chance)':lambda r,g:not up(r),'undecided':lambda r,g:up(r) and not dn(g) and not up(g)},[I]*2)
table('T2 as written',{'pass':lambda r,q,m:m and q=='below','stop':lambda r,q,m:q=='above','otherwise':lambda r,q,m:q=='across' or not up(r) or (q=='below' and not m)},[I,('below','across','above'),B])
# T3, finding: a0=A-A0, c=A-C, h=A-toughest hand-made, p0=A+ - A0, pa=A+ - A ; sv = solving part passed
W=[(-3,2),(-3,8),(2,3),(2,8),(8,20),(-15,-3)]
P=lambda a0,c,h,p0,pa,sv:up(a0) and up(c) and up(h) and sv
S=lambda a0,c,h,p0,pa,sv:not P(a0,c,h,p0,pa,sv) and (up(p0) or up(a0)) and ((up(p0) and up(pa) and not up(a0) and low(a0)) or (up(a0) and (low(h) or low(c))))
N=lambda a0,c,h,p0,pa,sv:not up(a0) and not up(p0)
table('T3 repaired',{'pass':P,'stop':S,'no verdict':N,'undecided':lambda *a:not P(*a) and not S(*a) and not N(*a)},[W]*5+[B])
print('T3 as written, precise tie and mere imprecision both called "unnecessary": A-A0 (2,8), A-F1 (-3,2) and (-15,20) both stop')
p=lambda b,t:up(b); s=lambda b,t:not up(b) and low(b)
table('T5 first part repaired (b = both, two tries, against toughest of: one try each / wrong pair / nothing)',{'helps':p,'stop':s,'undecided':lambda *a:not p(*a) and not s(*a)},[I,(0,)])
