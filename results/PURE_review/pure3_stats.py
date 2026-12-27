import json
from math import comb
from solve import parse,R
def mc(u,v):
    p=sum(a and not b for a,b in zip(u,v));q=sum(b and not a for a,b in zip(u,v));n=p+q
    one=sum(comb(n,i) for i in range(max(p,q),n+1))/2**n if n else 1
    return f"{p}:{q} two-sided {min(1,2*one):.4f} one-sided {one:.4f}"
s=lambda *w:[int(i in w) for i in range(8)]
F=dict(far=s(),far_exact=s(0,1,2,5,6),loose5=s(0,2,4,5,7),loose6=s(0,2,3,4,5,7),own=s(*range(8)))
G=dict(far=s(),far_exact=s(0,1,5,6),loose=s(0,4,5,7),own=s(1,2,3,4,5,6,7))
for a,b in [('far_exact','far'),('loose5','far'),('loose6','far'),('own','far_exact'),('own','loose5'),('own','loose6'),('far_exact','loose5')]: print('found',a,b,mc(F[a],F[b]))
for a,b in [('far_exact','far'),('loose','far'),('own','far_exact'),('own','loose'),('far_exact','loose')]: print('right',a,b,mc(G[a],G[b]))
# directions of NDBRAM against the kept mixtures of world 3 (A,D keep a+16b; B,C keep a+7b)
for c,(x,y),k in (('A',(2,7),16),('B',(1,8),7),('C',(9,15),7),('D',(3,1),16)): print('NDBRAM',c,(x+k*y)%19==0, 'a+cb with c =',-x*pow(y,-1,19)%19)
# "Whichever button you press, both numbers soon change": entries where one number or both stay
K={x['world']:x['id'] for x in json.load(open(R+'PURE1/key.json')) if x['arm']=='nothing'}
n=m=0
for w,i in K.items():
    q=parse(R+f'PURE1/texts/{i}.txt')
    for c in 'ABCD':
        for a,u in q['T'][c].items(): n+=1;m+=(a[0]==u[0] or a[1]==u[1])
        if q['T'][c][q['start']]==q['start']: print('world',w,'button',c,'leaves the start as it is')
print('entries in which a number stays',m,'of',n)
