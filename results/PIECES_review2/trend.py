"""exact tests on links FOUND (true pair named, or machine opened) and trend over the ordered arms, shuffled within machines"""
import itertools,math
from collections import Counter
C=math.comb
def fisher(a,n,b,m):
    k=a+b; p=lambda x:C(n,x)*C(m,k-x)/C(n+m,k); return sum(p(x) for x in range(max(0,k-m),min(n,k)+1) if p(x)<=p(a)*(1+1e-9))
for n,a in {'habit 1/6 v form 5/6':(1,6,5,6),'both habit runs 3/12 v form 5/6':(3,12,5,6),'habit 1/6 v pointer 2/6':(1,6,2,6)}.items(): print('found:',n,round(fisher(*a),3))
M={11:(0,1,1,1),12:(0,1,1,1),13:(0,0,0,1),14:(0,0,0,1),15:(0,0,0,1),16:(0,0,1,1),17:(0,0,0,0),18:(0,0,1,1)}  # nothing, habit, pointer, form; from recount.txt
def trend(cols,ms):
    d=Counter({0:1}); obs=0
    for m in ms:
        row=[M[m][c] for c in cols]; obs+=sum(i*x for i,x in enumerate(row)); e=Counter()
        for q in itertools.permutations(row):
            for s,w in d.items(): e[s+sum(i*x for i,x in enumerate(q))]+=w
        d=e
    return sum(w for s,w in d.items() if s>=obs)/sum(d.values())
for n,ms in (('all 8',range(11,19)),('six that need both',range(13,19))): print(n,'trend one-sided: four arms',round(trend((0,1,2,3),ms),5),'; nothing, habit, pointer only',round(trend((0,1,2),ms),3))
