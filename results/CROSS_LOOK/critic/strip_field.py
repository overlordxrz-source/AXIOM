"""Critic: is the look irrelevant by construction? Pair problems (16 of 27): wipe the field: keep only who clashes with whom, price 1 per look.
Then also shuffle the hand-chosen order of the things. Does the winner change?"""
import random,math
from natural_run import *
from collections import Counter
class Bare(Pair):
    def __init__(s,f,perm):
        s.n=f.n; s.unit=1; q=perm; s.items=[(i,) for i in range(f.n)]; s.w=[f.w[q[i]] for i in range(f.n)]
        s.m=[[q[i]!=q[j] and bool(f.clash(min(q[i],q[j]),max(q[i],q[j]))) for j in range(f.n)] for i in range(f.n)]
    def clash(s,i,j): return s.m[i][j]
def winner(fs):
    R=[runall(f) for f in fs]; ex=[next(r[m][0] for m in('table','middle','cutoff') if r[m][0] is not None) for r in R]
    ok=[m for m in M if all(r[m][0]==e for r,e in zip(R,ex))]; c={m:sum(math.log(r[m][1]) for r in R)/len(R) for m in M}; return min(ok,key=c.get)
same=sh=tot=0; mv=Counter()
for fi,(field,L) in enumerate(FIELDS.items()):
    for F in L:
        if not issubclass(F,Pair): continue
        for d in(0,1):
            for worth in('free','tied'):
                fs=[make(F,hash((fi,len(F.__name__),d))%1000*100+s+(50000 if worth=='tied' else 0),20,d,worth) for s in range(6)]
                a=winner(fs); b=winner([Bare(f,list(range(f.n))) for f in fs]); r=random.Random(7); q=[r.sample(range(f.n),f.n) for f in fs]; c=winner([Bare(f,p) for f,p in zip(fs,q)])
                tot+=1; same+=a==b; sh+=a==c; mv[(a,c)]+=a!=c
print('cases',tot,'same winner with the field wiped',same,'| also with the order shuffled',sh,{k:v for k,v in mv.items() if v})
