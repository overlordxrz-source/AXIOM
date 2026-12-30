"""The counts not covered by counts.py."""
import sys,random,bisect
sys.path.insert(0,'experiments/SWITCH1'); import choices as c
R=random.Random(9); W={}
def chk(n,ok): W.setdefault(n,[0,0]); W[n][0]+=1; W[n][1]+=not ok
def lb(b,x,lo,hi):
    k=0
    while lo<hi:
        m=(lo+hi)//2; k+=1
        if b[m]<x: lo=m+1
        else: hi=m
    return lo,k
def kmp(T,P):
    # own version: failure links by definition, compare count while scanning
    F=[max(j for j in range(i+1) if P[:j]==P[i+1-j:i+1]) for i in range(len(P))]; k=n=0
    for i in range(1,len(P)):       # cost of building the links
        k=F[i-1]
        while True:
            n+=1
            if P[i]==P[k] or k==0: break
            k=F[k-1]
    k=0
    for x in T:
        while True:
            n+=1
            if x==P[k]: k+=1; break
            if k==0: break
            k=F[k-1]
        if k==len(P): return n,True
    return n,False
def nat(a):
    n=len(a)-1; cut=[0]+[i for i in range(1,len(a)) if a[i]<a[i-1]]+[len(a)]; r=[a[i:j] for i,j in zip(cut,cut[1:])]
    while len(r)>1:
        q=[]
        for i in range(0,len(r),2):
            if i+1==len(r): q.append(r[i]); continue
            l,h=r[i],r[i+1]; i1=j1=0
            while i1<len(l) and j1<len(h):
                n+=1
                if l[i1]<=h[j1]: i1+=1
                else: j1+=1
            q.append(sorted(l+h))
        r=q
    return n
def full(a):
    if len(a)<2: return 0
    p=sorted((a[0],a[len(a)//2],a[-1]))[1]; return 3+len(a)+full([x for x in a if x<p])+full([x for x in a if x>p])
def myers(a,b):   # furthest points by definition through edit distances on every diagonal
    n,m=len(a),len(b); V={1:0}; k0=0; d=0
    while True:
        for k in range(-d,d+1,2):
            k0+=1; down=k==-d or (k!=d and V[k-1]<V[k+1]); x=V[k+1] if down else V[k-1]+1; y=x-k
            while x<n and y<m and a[x]==b[y]: x+=1; y+=1; k0+=1
            V[k]=x
            if x>=n and y>=m: return k0,d
        d+=1
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(p[j-1] if x==y else 1+min(p[j],q[-1]))
        p=q
    return p[-1]
for _ in range(5000):
    al=R.choice([1,2,4,200]); a=[R.randrange(al) for _ in range(R.randint(1,50))]; chk('natural',c.natural(a)==nat(a)); chk('quick, whole sort',c.quick(a)==full(a))
    T=bytes(R.randrange(R.choice([2,3])) for _ in range(60)); P=bytes(R.randrange(2) for _ in range(R.randint(2,6))); n,f=kmp(T,P); chk('prefix (kmp)',c.kmp(T,P)==n and f==(P in T))
    s=sorted({R.randrange(300) for _ in range(R.randint(1,15))}); b=sorted({R.randrange(300) for _ in range(R.randint(15,90))}); chk('lookups',c.lookups(s,b)==sum(lb(b,x,0,len(b))[1] for x in s))
    n=p=0
    for x in s:
        t=1
        while True:
            n+=1                     # every look at b[p+t]; the author also charges 1 when the list has ended
            if p+t>=len(b) or b[p+t]>=x: break
            t*=2
        p,k=lb(b,x,p,min(p+t+1,len(b))); n+=k
    chk('gallop',n==c.gallop(s,b))
    g=[R.randrange(3) for _ in range(R.randint(1,12))]; h=[R.randrange(3) for _ in range(R.randint(1,12))]; k,d=myers(g,h); chk('greedy (myers)',k==c.myers(g,h) and d==ed(g,h))
for n,v in W.items(): print(f'{n:<22} tried {v[0]} wrong {v[1]}')
