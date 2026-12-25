# concrete contradiction for a loop and a pair, by random search with the plain evaluator
import random,itertools
from cmpown import P
def find(loop,cs,items,tries=400000,seed=5):
    R=random.Random(seed); ps=[P(loop)]+[P(c) for c in cs]; seen={}
    for t in range(tries):
        n=R.randint(9,24); w=tuple(R.choice(items) for _ in range(n)); st=[p.run(w) for p in ps]; k=tuple(s[0] for s in st)
        if k in seen and seen[k]!=w:
            u=seen[k]
            for e in itertools.product(items,repeat=3):
                for front in(0,1):
                    a=[p.run(e+w if front else w+e)[0] for p in ps]; b=[p.run(e+u if front else u+e)[0] for p in ps]
                    if a!=b: return w,u,'values of both pieces',k,'further piece',e,'in front' if front else 'behind','values of the wholes',a,b
        seen.setdefault(k,w)
print(find('h=1; h<-add(h,x) | v=0; v<-add(add(v,x),h)',['v=0; v<-eq(v,0)','v=0; v<-add(eq(x,0),v)'],(0,1)))
print(find('h=1; h<-add(h,x) | v=0; v<-add(add(v,x),h)',['v=0; v<-add(eq(x,0),v)','v=0; v<-eq(add(v,x),1)'],(0,1)))
