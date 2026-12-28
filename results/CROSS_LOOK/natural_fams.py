"""Natural problems of six fields. Each: things with a worth, a condition; choose the worthiest allowed set.
Each field keeps its own data and its own test; every elementary step of a test is counted (C.c).
Interface: start(), can(S,i), add(S,i), key(S,k) = what matters for things k.. (front-end written by hand), bulk(i), text()."""
import random, math
class C: c=0
def rnd_word(r,l,al): return ''.join(r.choice(al) for _ in range(l))
class Fam:
    unit=1
    def fin(s,r,worth):
        s.n=len(s.items); b=[s.bulk(i) for i in range(s.n)]; mb=sum(b)/s.n or 1
        s.w=[r.randint(1,1000) if worth=='free' else max(1,int(300*b[i]/mb)+r.randint(0,60)) for i in range(s.n)]
    def bulk(s,i): return 1+(i*7919)%5
    def text(s): return '\n'.join(' '.join(map(str,x)) if isinstance(x,(tuple,list)) else str(x) for x in s.items)
class Pair(Fam):
    """condition holds if no two chosen things clash; clash(i,j) in the field's own terms, cost `unit` each"""
    def start(s):
        s.rows={}; return 0
    def row(s,i):
        if i not in s.rows:
            C.c+=s.unit*(s.n-1); m=1<<i
            for j in range(s.n):
                if j!=i and s.clash(min(i,j),max(i,j)): m|=1<<j
            s.rows[i]=m
        else: C.c+=1
        return s.rows[i]
    def can(s,S,i): C.c+=1; return not S>>i&1
    def add(s,S,i): return S|s.row(i)
    def key(s,S,k): C.c+=1; return S>>k
class SetF(Fam):
    """state = chosen things (tuple); ok(tuple) tests the condition"""
    def start(s): return ()
    def add(s,S,i): C.c+=1; return S+(i,)
    def key(s,S,k): C.c+=1; return S
# ---------- graphs
def graph(r,v,deg):
    E=set(); m=int(v*deg/2)
    while len(E)<m:
        a,b=sorted(r.sample(range(v),2)); E.add((a,b))
    return sorted(E)
class Forest(Fam):      # edges, no cycle
    def __init__(s,r,n,d):
        v=max(4,round(n/(1.3 if d==0 else 2.5))); 
        while v*(v-1)//2<n: v+=1
        E=set()
        while len(E)<n: E.add(tuple(sorted(r.sample(range(v),2))))
        s.v=v; s.items=sorted(E)
        s.last=[max([i for i,e in enumerate(s.items) if x in e] or [-1]) for x in range(v)]
    def start(s): return tuple(range(s.v))
    def can(s,S,i): C.c+=2; a,b=s.items[i]; return S[a]!=S[b]
    def add(s,S,i):
        C.c+=s.v; a,b=s.items[i]; x,y=sorted((S[a],S[b])); return tuple(x if t==y else t for t in S)
    def key(s,S,k):
        C.c+=s.v; d={}; return tuple(d.setdefault(S[x],len(d)) for x in range(s.v) if s.last[x]>=k)
class IndSet(Pair):     # vertices, no edge inside
    def __init__(s,r,n,d):
        E=graph(r,n,min(2.5 if d==0 else 6,(n-1)*.8)); s.E=set(E); s.items=[tuple([i]+[a+b-i for a,b in E if i in(a,b)]) for i in range(n)]
    def clash(s,i,j): return (i,j) in s.E
    def bulk(s,i): return len(s.items[i])
class Matching(Pair):   # edges, no shared end
    unit=2
    def __init__(s,r,n,d): Forest.__init__(s,r,n,d)
    def clash(s,i,j): return bool(set(s.items[i])&set(s.items[j]))
class IndForest(Fam):   # vertices, no cycle inside
    def __init__(s,r,n,d):
        E=graph(r,n,min(3 if d==0 else 6,(n-1)*.8)); s.nb=[[a+b-i for a,b in E if i in(a,b)] for i in range(n)]; s.items=[tuple([i]+s.nb[i]) for i in range(n)]
        s.lastnb=[max(x or [-1]) for x in s.nb]
    def bulk(s,i): return 1+len(s.nb[i])
    def start(s): return (-1,)*len(s.items)
    def can(s,S,i):
        C.c+=len(s.nb[i])+1; l=[S[j] for j in s.nb[i] if S[j]>=0]; return len(l)==len(set(l))
    def add(s,S,i):
        C.c+=s.n; l={S[j] for j in s.nb[i] if S[j]>=0}; return tuple(i if (t in l or j==i) else t for j,t in enumerate(S))
    def key(s,S,k):
        C.c+=s.n; d={}; return tuple(-1 if S[x]<0 else d.setdefault(S[x],len(d)) for x in range(k) if s.lastnb[x]>=k)
# ---------- timetables
class UnitJobs(Fam):    # one unit of time each, deadline
    def __init__(s,r,n,d):
        T=round(n*(.8 if d==0 else .45)); s.T=T; s.items=sorted((r.randint(1,T),) for _ in range(n)); s.dl=[x[0] for x in s.items]
    def start(s): return tuple(range(s.T+1))      # free room up to each time
    def can(s,S,i): C.c+=1; return S[s.dl[i]]>0
    def add(s,S,i):
        C.c+=s.T; L=list(S)
        for t in range(s.dl[i],s.T+1): L[t]-=1
        for t in range(s.T-1,-1,-1): L[t]=min(L[t],L[t+1])
        return tuple(L)
    def key(s,S,k): C.c+=s.T; return tuple(S[t] for t in sorted(set(s.dl[k:])))
class OneRoom(Pair):    # intervals, one room
    unit=2
    def __init__(s,r,n,d):
        L=3*n if d==0 else 1.2*n; it=[]
        for _ in range(n): a=r.randint(0,int(L)); it.append((a,a+r.randint(2,12)))
        s.items=sorted(it,key=lambda x:x[1])
    def clash(s,i,j): a,b=s.items[i],s.items[j]; return a[0]<b[1] and b[0]<a[1]
    def bulk(s,i): return s.items[i][1]-s.items[i][0]
class LateJobs(SetF):   # lengths and deadlines
    def __init__(s,r,n,d):
        hi=12 if d==0 else 4000; p=[r.randint(1,hi) for _ in range(n)]; T=int(sum(p)*.6); s.items=sorted(((r.randint(hi,max(hi+1,T)),x) for x in p)); 
    def bulk(s,i): return s.items[i][1]
    def can(s,S,i):
        C.c+=len(S)+1; t=0
        for j in sorted(S+(i,)):
            t+=s.items[j][1]
            if t>s.items[j][0]: return False
        return True
    def key(s,S,k): C.c+=1; return sum(s.items[j][1] for j in S)
class Rooms(SetF):      # intervals, 2 or 3 rooms, sorted by start
    def __init__(s,r,n,d):
        s.k=2+d; it=[]
        for _ in range(n): a=r.randint(0,int(1.3*n)); it.append((a,a+r.randint(3,14)))
        s.items=sorted(it)
    def bulk(s,i): return s.items[i][1]-s.items[i][0]
    def can(s,S,i):
        C.c+=2*len(S)+1; a,b=s.items[i]; T=[s.items[j] for j in S if s.items[j][0]<b and a<s.items[j][1]]
        return all(sum(x[0]<=t<x[1] for x in T)<s.k for t in [a]+[x[0] for x in T if x[0]>a])
    def key(s,S,k):
        C.c+=len(S); t=s.items[k][0] if k<s.n else 10**9; return tuple(sorted(s.items[j][1] for j in S if s.items[j][1]>t))
class Workers(SetF):    # tasks, each done by one of the qualified people
    def __init__(s,r,n,d):
        s.W=max(3,round(n*(.6 if d==0 else .35))); s.items=[tuple(sorted(r.sample(range(s.W),r.randint(1,min(3,s.W))))) for _ in range(n)]
    def bulk(s,i): return len(s.items[i])
    def can(s,S,i):
        M={}
        def aug(t,seen):
            for p in s.items[t]:
                C.c+=1
                if p not in seen:
                    seen.add(p)
                    if p not in M or aug(M[p],seen): M[p]=t; return True
            return False
        return all(aug(t,set()) for t in S+(i,))
    def key(s,S,k): return sum(1<<i for i in range(s.n) if i in S or not s.can(S,i))
# ---------- text and sequences
class Rising(Pair):     # positions, values rise
    def __init__(s,r,n,d): 
        x=r.sample(range(1,5*n),n) if d==0 else [int(3*i+r.gauss(0,12)) for i in range(n)]; s.items=[(v,) for v in x]
    def clash(s,i,j): return s.items[i][0]>=s.items[j][0]
class Common(Pair):     # equal letters of two words, order kept
    unit=2
    def __init__(s,r,n,d):
        al='acgt' if d==0 else 'abcdefghij'; L=max(3,int((n*len(al))**.5))
        while True:
            s.a,s.b=rnd_word(r,L,al),rnd_word(r,L,al); P=[(i,j) for i in range(L) for j in range(L) if s.a[i]==s.b[j]]
            if len(P)>=n: break
            L+=1
        s.items=sorted(r.sample(P,n))
    def clash(s,i,j): a,b=s.items[i],s.items[j]; return not(a[0]<b[0] and a[1]<b[1])
    def text(s): return s.a+'\n'+s.b
class Occur(Pair):      # places where given words occur in a text, no overlap
    unit=2
    def __init__(s,r,n,d):
        al='ab' if d==0 else 'abcd'; L=n*(2 if d==0 else 1)+6; s.t=rnd_word(r,L,al); it=set()
        while len(it)<n: l=r.randint(2,6); p=r.randint(0,L-l); it.add((p+l,p))
        s.items=sorted(it); s.words=sorted({s.t[p:e] for e,p in it})
    def clash(s,i,j): return s.items[j][1]<s.items[i][0]
    def bulk(s,i): return s.items[i][0]-s.items[i][1]
    def text(s): return s.t+'\n'+'\n'.join(s.words)
class Fold(Pair):       # letter pairs that may bond, none crossing, each letter once
    unit=3
    def __init__(s,r,n,d):
        ok={'au','ua','gc','cg'}; L=n//2+6 if d==0 else n+6
        while True:
            s.t=rnd_word(r,L,'acgu'); P=[(i,j) for i in range(L) for j in range(i+3,L) if s.t[i]+s.t[j] in ok]
            if len(P)>=n: break
            L+=1
        s.items=sorted(r.sample(P,n))
    def clash(s,x,y):
        a,b=s.items[x]; c,d=s.items[y]; return len({a,b,c,d})<4 or (a<c<b<d) or (c<a<d<b)
    def bulk(s,i): return s.items[i][1]-s.items[i][0]
    def text(s): return s.t
class Prefix(Pair):     # words, none the beginning of another
    unit=3
    def __init__(s,r,n,d):
        W=set(); 
        while len(W)<n: W.add(rnd_word(r,r.randint(1,6 if d==0 else 4),'ab' if d==0 else 'abc'))
        s.items=sorted(W)
    def clash(s,i,j): return s.items[j].startswith(s.items[i])
    def bulk(s,i): return len(s.items[i])
# ---------- geometry
class Labels(Pair):     # rectangles, no overlap
    unit=4
    def __init__(s,r,n,d):
        L=int((n*(60 if d==0 else 22))**.5); s.items=sorted((r.randint(0,L),r.randint(0,L),r.randint(3,9),r.randint(3,9)) for _ in range(n))
    def clash(s,i,j): a,b=s.items[i],s.items[j]; return a[0]<b[0]+b[2] and b[0]<a[0]+a[2] and a[1]<b[1]+b[3] and b[1]<a[1]+a[3]
    def bulk(s,i): return s.items[i][2]*s.items[i][3]
class Apart(Pair):      # points at least 10 apart
    unit=5
    def __init__(s,r,n,d):
        L=int((n*(180 if d==0 else 60))**.5); s.items=sorted((r.randint(0,L),r.randint(0,L)) for _ in range(n))
    def clash(s,i,j): a,b=s.items[i],s.items[j]; return (a[0]-b[0])**2+(a[1]-b[1])**2<100
class Bridges(Pair):    # segments between two banks, none crossing
    unit=2
    def __init__(s,r,n,d):
        if d==0: s.items=sorted(zip(r.sample(range(9*n),n),r.sample(range(9*n),n)))
        else: a=r.sample(range(9*n),n); s.items=sorted((x,x+r.randint(-2*n,2*n)) for x in a)
    def clash(s,i,j): a,b=s.items[i],s.items[j]; return a[1]>=b[1] or a[0]>=b[0]
    def bulk(s,i): return 1+abs(s.items[i][0]-s.items[i][1])
class Chords(Pair):     # chords of a round table, none crossing (ends may be shared)
    unit=4
    def __init__(s,r,n,d):
        v=max(6,round(n*(.6 if d==0 else 1.5))); E=set()
        while len(E)<n: E.add(tuple(sorted(r.sample(range(v),2))))
        s.items=sorted(E)
    def clash(s,x,y): a,b=s.items[x]; c,d=s.items[y]; return (a<c<b<d) or (c<a<d<b)
    def bulk(s,i): return s.items[i][1]-s.items[i][0]
# ---------- whole numbers
class NoDivisor(Pair):
    def __init__(s,r,n,d): s.items=[(x,) for x in sorted(r.sample(range(2,2*n+2 if d==0 else 5*n),n))]
    def clash(s,i,j): return s.items[j][0]%s.items[i][0]==0
    def bulk(s,i): return s.items[i][0]
class Coprime(Pair):
    unit=5
    def __init__(s,r,n,d): s.items=[(x,) for x in sorted(r.sample(range(2,2*n+2 if d==0 else 10*n),n))]
    def clash(s,i,j): return math.gcd(s.items[i][0],s.items[j][0])>1
    def bulk(s,i): return s.items[i][0]
class Sidon(SetF):      # all differences different
    def __init__(s,r,n,d): s.items=[(x,) for x in sorted(r.sample(range(1,2*n if d==0 else 8*n),n))]
    def bulk(s,i): return s.items[i][0]
    def can(s,S,i):
        C.c+=len(S)*(len(S)+1)//2+1; v=[s.items[j][0] for j in S+(i,)]; D=set()
        for a in range(len(v)):
            for b in range(a):
                x=abs(v[a]-v[b])
                if x in D: return False
                D.add(x)
        return True
class Xor(Fam):         # no chosen numbers cancel under bitwise addition
    def __init__(s,r,n,d): b=max(3,round(n*(.6 if d==0 else .35))); s.items=[(x,) for x in sorted(r.sample(range(1,2**b),min(n,2**b-1)))]
    def start(s): return ()
    def red(s,S,x):
        for b in S: C.c+=1; x=min(x,x^b)
        return x
    def can(s,S,i): C.c+=1; return s.red(S,s.items[i][0])>0
    def add(s,S,i): return tuple(sorted(S+(s.red(S,s.items[i][0]),),reverse=True)) 
    def key(s,S,k):      # fully reduced basis: one name per span (first version kept only which later numbers are blocked: WRONG, caught by the control)
        B=[]
        for x in sorted(S):
            for y in B: C.c+=1; x=min(x,x^y) if (x>>(y.bit_length()-1))&1 else x
            B.append(x)
        return tuple(B)
    def bulk(s,i): return s.items[i][0].bit_length()
# ---------- packing
class Bag(Fam):         # sizes, one limit (d=0 small sizes, d=1 large) 
    def __init__(s,r,n,d): hi=15 if d==0 else 100000; s.items=[(r.randint(1,hi),) for _ in range(n)]; s.cap=int(sum(x[0] for x in s.items)*.4)
    def bulk(s,i): return s.items[i][0]
    def start(s): s.suf=[sum(x[0] for x in s.items[k:]) for k in range(len(s.items)+1)]; return s.cap
    def can(s,S,i): C.c+=1; return s.items[i][0]<=S
    def add(s,S,i): C.c+=1; return S-s.items[i][0]
    def key(s,S,k): C.c+=1; return min(S,s.suf[k])
    def text(s): return str(s.cap)+'\n'+Fam.text(s)
class Bag2(Fam):        # weight and volume
    def __init__(s,r,n,d): hi=9 if d==0 else 100000; s.items=[(r.randint(1,hi),r.randint(1,hi)) for _ in range(n)]; s.cap=tuple(int(sum(x[q] for x in s.items)*.4) for q in(0,1))
    def bulk(s,i): return sum(s.items[i])
    def start(s): return s.cap
    def can(s,S,i): C.c+=2; return s.items[i][0]<=S[0] and s.items[i][1]<=S[1]
    def add(s,S,i): C.c+=2; return (S[0]-s.items[i][0],S[1]-s.items[i][1])
    def key(s,S,k): C.c+=1; return S
    def text(s): return ' '.join(map(str,s.cap))+'\n'+Fam.text(s)
class Boxes(SetF):      # two equal boxes
    def __init__(s,r,n,d): hi=9 if d==0 else 2000; s.items=[(r.randint(1,hi),) for _ in range(n)]; s.cap=max(hi,int(sum(x[0] for x in s.items)*.25))
    def bulk(s,i): return s.items[i][0]
    def loads(s,S):
        L={0}; t=0
        for j in S: C.c+=len(L); x=s.items[j][0]; t+=x; L|={l+x for l in L if l+x<=s.cap}
        return L,t
    def can(s,S,i): L,t=s.loads(S+(i,)); return any(t-l<=s.cap for l in L)
    def key(s,S,k): L,t=s.loads(S); return frozenset((l,t-l) for l in L if t-l<=s.cap and l<=t-l)
    def text(s): return str(s.cap)+'\n'+Fam.text(s)
class Disjoint(Pair):   # bundles that share no part
    unit=3
    def __init__(s,r,n,d): v=round(n*(1.2 if d==0 else .5))+3; s.items=[tuple(sorted(r.sample(range(v),r.randint(1,4)))) for _ in range(n)]
    def clash(s,i,j): return bool(set(s.items[i])&set(s.items[j]))
    def bulk(s,i): return len(s.items[i])
class Quota(Fam):       # at most q of each sort
    def __init__(s,r,n,d): s.g=max(2,round(n/(6 if d==0 else 3))); s.q=[r.randint(1,3) for _ in range(s.g)]; s.items=sorted((r.randrange(s.g),) for _ in range(n))
    def start(s): return tuple(s.q)
    def can(s,S,i): C.c+=1; return S[s.items[i][0]]>0
    def add(s,S,i): C.c+=1; g=s.items[i][0]; return S[:g]+(S[g]-1,)+S[g+1:]
    def key(s,S,k): C.c+=1; return tuple(S[g] for g in sorted({x[0] for x in s.items[k:]}))
    def text(s): return ' '.join(map(str,s.q))+'\n'+Fam.text(s)
FIELDS={'graphs':[Forest,IndSet,Matching,IndForest],'timetables':[UnitJobs,OneRoom,LateJobs,Rooms,Workers],
 'text':[Rising,Common,Occur,Fold,Prefix],'geometry':[Labels,Apart,Bridges,Chords],'numbers':[NoDivisor,Coprime,Sidon,Xor],
 'packing':[Bag,Bag2,Boxes,Disjoint,Quota]}
def make(F,seed,n,d,worth):
    r=random.Random(seed); f=F(r,n,d); f.fin(r,worth); return f
