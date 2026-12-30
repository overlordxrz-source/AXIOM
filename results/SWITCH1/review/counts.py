"""Independent checks of the step counts in choices.py: right results and counts, on small and random inputs."""
import sys,random,heapq,math
sys.path.insert(0,'experiments/SWITCH1'); import choices as c
R=random.Random(5); bad={}
def chk(n,ok,info=''): bad.setdefault(n,[0,0,'']); bad[n][0]+=1; bad[n][1]+=not ok; bad[n][2]=bad[n][2] or ('' if ok else str(info)[:150])
class N:
    n=0
    def __init__(s,v): s.v=v
    def __lt__(s,o): N.n+=1; return s.v<o.v
def ins(a):
    a=a[:]; k=0
    for i in range(1,len(a)):
        j=i
        while j>0:
            k+=1
            if a[j-1]>a[j]: a[j-1],a[j]=a[j],a[j-1]; j-=1
            else: break
    return k
def mrg(a):
    if len(a)<2: return a,0
    m=len(a)//2; l,x=mrg(a[:m]); r,y=mrg(a[m:]); o=[]; k=0; l=l[::-1]; r=r[::-1]
    while l and r: k+=1; o.append(l.pop() if l[-1]<=r[-1] else r.pop())
    return o+l[::-1]+r[::-1],x+y+k
def lcs_d(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(p[j-1] if x==y else 1+min(p[j],q[j-1]))
        p=q
    return p[-1]
for t in range(6000):
    al=R.choice([1,2,3,8,250]); a=[R.randrange(al) for _ in range(R.randint(1,40))]; n=len(a)
    chk('insertion',c.insertion(a)==ins(a),(a,c.insertion(a),ins(a))); chk('merge',c.merge(a)==mrg(a),a)
    k=R.randint(1,n); N.n=0; heapq.nsmallest(k,[N(x) for x in a]); chk('heap k',N.n==c.heap(a,k))
    # right results of quickselect: rerun with trace
    b,q=a,k-1; cost=0
    while len(b)>1:
        p=sorted((b[0],b[len(b)//2],b[-1]))[1]; cost+=3+len(b); l=[x for x in b if x<p]; g=[x for x in b if x>p]; e=len(b)-len(l)-len(g)
        if q<len(l): b=l
        elif q<len(l)+e: b=[p]; q=0
        else: b,q=g,q-len(l)-e
    chk('split',cost==c.quick(a,k-1) and b[q]==sorted(a)[k-1],(a,k))
    al=R.choice([2,3,20]); T=bytes(R.randrange(al) for _ in range(R.randint(5,80))); P=bytes(R.randrange(al) for _ in range(R.randint(2,5)))
    if len(P)<=len(T):
        i=T.find(P); end=i if i>=0 else len(T)-len(P)
        cn=0
        for s in range(end+1):
            for u in range(len(P)):
                cn+=1
                if T[s+u]!=P[u]: break
        chk('naive',cn==c.naive(T,P)); 
        # horspool: found place must equal find
        m=len(P); s=0; h=m
        while s<=len(T)-m:
            u=m
            while u and T[s+u-1]==P[u-1]: u-=1; h+=1
            if u==0: break
            h+=2; x=T[s+m-1]; r=P[:-1].rfind(bytes([x])); s+=m-1-r if r>=0 else m
        chk('horspool',h==c.horspool(T,P) and (s==i if i>=0 else s>len(T)-m),(T,P))
    s=sorted(set(R.randrange(200) for _ in range(R.randint(1,20)))); b=sorted(set(R.randrange(200) for _ in range(R.randint(20,90)))); 
    # gallop: does every search end at the right place?
    p=0; ok=True
    for x in s:
        st=1
        while p+st<len(b) and b[p+st]<x: st*=2
        lo,hi=p,min(p+st+1,len(b)); import bisect
        q=bisect.bisect_left(b,x,lo,hi); ok&=q==bisect.bisect_left(b,x); p=q
    chk('gallop place',ok,(s,b))
    i=j=k=0
    while i<len(s) and j<len(b):
        k+=1
        if b[j]<s[i]: j+=1
        else: i+=1
    chk('side by side',k==c.zip2(s,b)[1])
    # both-equal: an intersection moves both; count if one 3-way test moves both
    g=[R.randrange(4) for _ in range(R.randint(1,12))]; h=[R.randrange(4) for _ in range(R.randint(1,12))]
    D=lcs_d(g,h); full=sum(d+1 for d in range(D)); mc=c.myers(g,h); chk('myers >= rounds',mc>full and mc<=full+D+1+(len(g)+len(h)+2)*(D+2),(g,h,mc,D))
    # tree
    w=sorted({bytes(R.randrange(4) for _ in range(5)) for _ in range(R.randint(1,40))}); L=R.randint(1,5); x=R.choice(w)[:L]
    lv=[sorted({y[:i] for y in w}) for i in range(6)]
    from collections import deque
    Q=deque([b'']); bf=0
    kids={}
    for l in lv[1:]:
        for y in l: kids.setdefault(y[:-1],[]).append(y)
    while Q:
        y=Q.popleft(); bf+=1
        if y==x: break
        Q.extend(kids.get(y,[]))
    S=[b'']; df=0
    while S:
        y=S.pop(); df+=1
        if y==x: break
        S.extend(kids.get(y,[])[::-1])
    pre=sorted(y for l in lv for y in l)
    chk('tree bfs',bf==sum(len(l) for l in lv[:L])+bisect.bisect_right(lv[L],x)); chk('tree dfs',df==bisect.bisect_right(pre,x))
    if L==5: chk('depth 5: deep first never loses',df<=bf)
    if L==1: chk('depth 1: level by level never loses',bf<=df)
for n,v in bad.items(): print(f'{n:<40} tried {v[0]:>5} wrong {v[1]:>5}  {v[2]}')
for n in (50,400):
    a=[0]*n; print('all equal, n',n,'k=1,2,5: heap',[c.heap(a,k) for k in (1,2,5)],'split',[c.quick(a,k-1) for k in (1,2,5)])
    a=[R.randrange(256) for _ in range(n)]; print('random    n',n,'k=1,2,5: heap',[c.heap(a,k) for k in (1,2,5)],'split',[c.quick(a,k-1) for k in (1,2,5)])
T=bytes([1])*4000
for m in (2,3,4,8): P=bytes(range(10,10+m)); print('no letter of the pattern in the text, m',m,'naive',c.naive(T,P),'skip',c.horspool(T,P))
