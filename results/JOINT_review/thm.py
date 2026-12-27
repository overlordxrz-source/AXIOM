"""Reviewer's own checks of CLUES_TOGETHER sections 1 and 2. Own code, nothing imported from the subject."""
import itertools as it, random, heapq
from functools import lru_cache
r = random.Random(77)
def partitions(n):
    out=[[0]]
    for i in range(1,n): out=[a+[c] for a in out for c in range(max(a)+2)]
    return [tuple(a) for a in out]
def groups(lab):
    D={}
    for i,l in enumerate(lab): D.setdefault(l,[]).append(i)
    return [tuple(g) for g in D.values()]
def join(a,b): return tuple(zip(a,b))
def brute(S,p,c,free=False):
    b=1e18
    for o in it.permutations(S):
        s=t=0
        for k,x in enumerate(o):
            if not(free and k==len(o)-1): s+=c[x]
            t+=p[x]*s
        b=min(b,t)
    return b
def rnd(n,uneq=True):
    q=[r.random()**r.choice((1,4,8))+1e-4 for _ in range(n)]; z=sum(q); return [x/z for x in q],[r.choice((1,1,r.uniform(.05,5))) if uneq else 1. for _ in range(n)]
print("1. THEOREM 1, real-valued chances and prices, every order tried")
bad=badf=np_=0
for n in (3,4,5):
    P=partitions(n)
    for _ in range(6 if n<5 else 3):
        p,c=rnd(n); f=lru_cache(None)(lambda S:brute(S,p,c)); cost=lambda l:sum(f(g) for g in groups(l)); z=cost((0,)*n)
        for a in P:
            w=sum(p[i]*c[i] for i in range(n))+sum(min(p[i]*c[j],p[j]*c[i]) for i in range(n) for j in range(i) if a[i]==a[j]); badf+=abs(w-cost(a))>1e-9
        for a,b in it.combinations(P,2):
            np_+=1; bad+=(z-cost(join(a,b)))-(z-cost(a))-(z-cost(b))>1e-9
print("   pairs",np_,"surplus found",bad,"formula wrong",badf)
print("2. FREE LAST CHECK: surplus / sum p_i c_i (mean price of checking the true answer), and / dearest check")
best=[0,0]; over=0; cnt=0
for n in (3,4):
    P=partitions(n)
    for _ in range(150 if n<5 else 0):
        p,c=rnd(n); f=lru_cache(None)(lambda S:brute(S,p,c,True)); cost=lambda l:sum(f(g) for g in groups(l)); z=cost((0,)*n); mp=sum(x*y for x,y in zip(p,c))
        for a,b in it.combinations(P,2):
            cnt+=1; s=cost(a)+cost(b)-z-cost(join(a,b)); over+=s>mp+1e-9; best=[max(best[0],s/mp),max(best[1],s/max(c))]
print("   random pairs",cnt,"largest",[round(x,4) for x in best],"above the bound sum p c:",over)
for e in (1/55,.01,.001,1e-5):
    p=[e,e,1-3*e,e]; c=[1.]*4; co=lambda l:sum(brute(g,p,c,True) for g in groups(l)); a,b=(0,0,1,1),(0,1,0,1)
    print(f"   chances (e,e,1-3e,e), e={e:.5f}: surplus {co(a)+co(b)-co((0,)*4)-co(join(a,b)):.5f}   (1-5e = {1-5*e:.5f})")
print("3. OWN EXAMPLE 1|2 , 2|3: worth as DEFINED (averaged over the true answer)")
p,c=[1/3]*3,[1.]*3; co=lambda l:sum(brute(g,p,c) for g in groups(l)); a,b=(0,0,1),(1,0,0); print("   none",co((0,0,0)),"A",round(co(a),4),"B",round(co(b),4),"both",co(join(a,b)))
print("4. CONTENT OF THE OTHER CLUE SEEN: chances .01 .01 .98, B parts {1}|{2,3}, A parts {1,2}|{3}")
p=[.01,.01,.98]; co=lambda l:sum(brute(g,p,c) for g in groups(l)); print("   worth of B alone",round(co((0,0,0))-co((0,1,1)),4),"| after A has said '1 or 2':",brute((0,1),[.5,.5],c)-1)
print("5. CLUES THAT COST: best play (checks and clues in any order, stop when found). F(nothing), F(A), F(B), F(A,B)")
def F(p,c,cl,q):
    @lru_cache(None)
    def f(S,rem):
        if not S: return 0.
        w=sum(p[i] for i in S); b=min(c[i]*w+f(tuple(x for x in S if x!=i),rem) for i in S)
        for k in rem:
            D={}
            for i in S: D.setdefault(cl[k][i],[]).append(i)
            b=min(b,q[k]*w+sum(f(tuple(g),tuple(x for x in rem if x!=k)) for g in D.values()))
        return b
    al=tuple(range(len(p))); return [f(al,x) for x in ((),(0,),(1,),(0,1))]
top=(0,);nn=0;sup=0;top2=(0,)
for t in range(60000):
    n=r.choice((3,4,5)); p,c=rnd(n,False); 
    if t%3==0: p=[1/n]*n
    a,b=[tuple(r.randrange(2) for _ in range(n)) for _ in range(2)]; q=(r.uniform(0,1.5),r.uniform(0,1.5)); v=F(p,c,(a,b),q); s=(v[1]+v[2]-v[0]-v[3]); nn+=1; sup+=s>1e-9
    if s>top[0]+1e-9: top=(s,[round(x,3) for x in p],a,b,[round(x,3) for x in q],[round(x,4) for x in v])
    if v[0]-v[1]<1e-12 and v[0]-v[2]<1e-12 and v[0]-v[3]>top2[0]: top2=(v[0]-v[3],[round(x,3) for x in p],a,b,[round(x,3) for x in q],[round(x,4) for x in v])
print("   games",nn,"with a surplus",sup,"largest",top); print("   neither pays alone, both together do; largest:",top2)
print("   by hand: 8 equal answers in a 2x2x2 cube?",F([1/8]*8,[1.]*8,((0,0,0,0,1,1,1,1),(0,0,1,1,0,0,1,1)),(1.9,1.9)))
print("6. GIVING UP ALLOWED: reward R for the answer, N equal answers, check 1: value = max(0, R-(n+1)/2)")
V=lambda n,R:max(0,R-(n+1)/2)
for R in (20,30): print(f"   N 100, R {R}: nothing {V(100,R)}, one halving clue {V(50,R)}, both {V(25,R)}")
print("7. ONLY ONE TRY: 4 equal answers, chance to be right: nothing .25, A .5, B .5, both 1 (worth .25, .25, .75)")
print("8. CLUES ABOUT THE ANSWER THAT MAY BE WRONG, errors independent, no shared quantity: answer 1 with .8, 2 with .2, each clue right in 7 of 10")
pr=(.8,.2); g=.7
def noisy(k):
    t=0
    for s in it.product((0,1),repeat=k):
        w=[pr[y]*__import__('math').prod(g if x==y else 1-g for x in s) for y in (0,1)]; t+=max(w)+2*min(w)
    return t
print("   checks: nothing %.4f, one clue %.4f, two %.4f, three %.4f"%tuple(noisy(k) for k in range(4)))
print("9. SEVERAL CHECKS AT ONCE (rounds of k), and HALVING QUESTIONS (best yes/no questions, Huffman)")
def rounds(S,p,k): return sum(x*(i//k+1) for i,x in enumerate(sorted((p[i] for i in S),reverse=True)))
def huff(S,p):
    h=[p[i] for i in S]; heapq.heapify(h); t=0
    while len(h)>1: x=heapq.heappop(h)+heapq.heappop(h); t+=x; heapq.heappush(h,x)
    return t
for name,fn in (("rounds of 2",lambda S,p:rounds(S,p,2)),("rounds of 3",lambda S,p:rounds(S,p,3)),("halving",huff)):
    b=(0,);z0=(0,)
    for t in range(500):
        n=r.choice((3,4,5)); p=[1/n]*n if t%5==0 else rnd(n)[0]; P=partitions(n); cm=lru_cache(None)(lambda S:fn(S,p)); co=lambda l:sum(cm(g) for g in groups(l)); z=co((0,)*n)
        C={a:co(a) for a in P}
        for x,y in it.combinations(P if n<5 else r.sample(P,25),2):
            s=C[x]+C[y]-z-co(join(x,y))
            if s>b[0]+1e-9: b=(s,x,y,[round(v,3) for v in p],[round(v,3) for v in(z,C[x],C[y],co(join(x,y)))])
            if z-C[x]<1e-12 and z-C[y]<1e-12 and s>z0[0]+1e-9: z0=(s,x,y,[round(v,3) for v in p])
    print("  ",name,"largest surplus",b,"| both worth nothing alone:",z0)
print("10. 'IS THE NOTE RIGHT?' N=6, note right in half the cases")
N=6
print("   wrong = names an answer by lot : note alone",.5*(1)+.5*(1/N*1+(N-1)/N*(1+N/2)),"note + 'is it right?'",.5+.5*(N+1)/2)
print("   wrong = names a FALSE answer   : note alone",.5+.5*(1+N/2),"note + 'is it right?'",.5+.5*N/2)
