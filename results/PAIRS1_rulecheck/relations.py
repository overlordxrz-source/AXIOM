"""The chain of PAIRS1's numbers checked by trying everything on small random tables (own code, no solver).  python3 -B relations.py"""
import itertools as it,random
R=random.Random(5); n=0; strict={k:0 for k in('s<a','s<tau','tau<W-1','a<E','tau<E','E<W(W-1)/2','W<2E','A-like without B-like','B-like without A-like')}
def most(sets): return max(k for k in range(1,len(sets)+1) for c in it.combinations(sets,k) if all(not x&y for x,y in it.combinations(c,2)))
def least(el,ok): return next(k for k in range(1,len(el)+1) for c in it.combinations(el,k) if ok(set(c)))
for _ in range(3000):
    C=R.randint(4,7); al=[frozenset(p) for p in it.combinations(range(C),2)]; L=[frozenset(R.sample(al,min(len(al),R.choice((1,1,2,3))))) for _ in range(R.randint(2,6))]
    U=[frozenset().union(*x) for x in L]; s=most(U); a=most(L); tau=least(range(C),lambda T:all(T&u for u in U)); E=least(al,lambda Q:all(Q&x for x in L)); W=least(range(C),lambda T:all(any(p<=T for p in x) for x in L)); m=max(map(len,U))
    assert s<=a<=E<=W*(W-1)//2 and s<=tau<=min(E,W-1) and W<=2*E and tau<=s*m,(s,a,tau,E,W); n+=1
    if all(len(x)==1 for x in L): assert tau<=2*s
    for k,v in(('s<a',s<a),('s<tau',s<tau),('tau<W-1',tau<W-1),('a<E',a<E),('tau<E',tau<E),('E<W(W-1)/2',E<W*(W-1)//2),('W<2E',W<2*E),('A-like without B-like',a>tau),('B-like without A-like',tau>a)): strict[k]+=v
print('tables',n,'| no relation violated | how often each is strict:',strict)
