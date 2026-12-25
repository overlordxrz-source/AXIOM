# author's quick check of the reviewer's key number: the 19 shortest companion formulas, first in the listing, no loop looked at
import random
R='results/PAIRS1/'; g={}; t={}
for l in open(R+'wide_gen.txt'):
    if l.startswith('G '): p=l.rstrip('\n').split(' ',5); g[int(p[1])]=int(p[2]); t[int(p[1])]=p[5]
L=[]
for z in(0,1):
    for l in open(R+'recount_%d.pooled.txt'%z):
        if l.startswith('L '):
            h,b=l.rstrip('\n').rsplit('|',1)
            if h.split(' ')[2]=='2': L.append([tuple(g[int(x)] for x in q.split(',')) for q in b.split()])
order=sorted(t,key=lambda i:(t[i].count('('),i))
def pick(n):
    S=[]
    for i in order:
        if g[i] not in S: S.append(g[i])
        if len(S)==n: return set(S)
served=lambda S:sum(any(a in S and b in S for a,b in l) for l in L)
print('rescued loops',len(L))
for n in(5,10,19): print(n,'shortest serve',served(pick(n)),'= %.1f%%'%(100*served(pick(n))/len(L)))
G=sorted(set(g.values())); r=random.Random(1); print('19 random groups serve %.1f%%'%(sum(served(set(r.sample(G,19))) for _ in range(200))/2/len(L)))
