"""Own check of the follow-up's word example, plus a word list that is already on this Mac. python experiments/followup/strings.py small | PART OF"""
import sys, re, itertools as it, collections
def parts(s): return sorted({s[i:j] for i in range(len(s)) for j in range(i+2,len(s)) if s[i:j] in s[j:]},key=len)
def seg(s,Z):                                       # fewest ready pieces that spell s
    m=[0]+[99]*len(s)
    for e in range(1,len(s)+1): m[e]=min([m[e-1]+1]+[m[e-len(z)]+1 for z in Z if len(z)<=e and s[e-len(z):e]==z and z!=s])
    return m[-1]
def best(s):                                        # branch over which repeated pieces are built (shortest first)
    P=parts(s); b=[len(s)-1]
    def go(i,Z,c):
        b[0]=min(b[0],c+seg(s,Z)-1)
        for j in range(i,len(P)):
            d=c+seg(P[j],Z)-1
            if d+1<b[0]: go(j+1,Z+[P[j]],d)
    go(0,[],0); return b[0]
def walk(s):                                        # independent: iterative deepening over sets of built strings
    def go(H,left):
        if s in H: return True
        if not left or max(map(len,H))*2**left<len(s): return False
        return any(go(H|{x+y},left-1) for x in H for y in H if x+y in s and x+y not in H)
    return next(t for t in range(len(s)) if go(frozenset(s),t))
def pair(s,rev):                                    # "always join the most frequent neighbours", ties by first or last seen
    a,n,done=list(s),0,set()
    while len(a)>1:
        c=collections.Counter(zip(a,a[1:])); o=list(c)[::-1] if rev else list(c); p=max(o,key=lambda q:c[q])
        if c[p]<2: return n+len(a)-1
        n+=(p[0]+p[1]) not in done; done.add(p[0]+p[1]); r=[]; i=0
        while i<len(a):
            hit=i+1<len(a) and (a[i],a[i+1])==p; r.append(p[0]+p[1] if hit else a[i]); i+=2 if hit else 1
        a=r
    return n
if sys.argv[1]=='small':
    S=[''.join(p) for n in range(1,8) for p in it.product('ab',repeat=n)]; print('strings',len(S),'| two methods differ on',sum(best(s)!=walk(s) for s in S)); print('abab: tree 3, shared',best('abab'),'| aaabaab:',best('aaabaab'),'greedy',pair('aaabaab',0),pair('aaabaab',1))
    f=[s for s in S if min(pair(s,0),pair(s,1))>best(s)]; print('both greedy orders miss (length up to 7):',f)
    seed=(0,0,2,2,3,3,4,4); C,N=collections.Counter(),0
    for a in it.product(*(range(2+i//2) for i in range(8))):
        v=['a','b']
        for i in range(0,8,2): v.append(v[a[i]]+v[a[i+1]])
        N+=1; C[sum(x!=y for x,y in zip(a,seed))]+=v[-1]=='aaabaab'
    print('programs',N,'| solutions by number of changed words',dict(sorted((k,v) for k,v in C.items() if v)))
    for L in (8,9,10,11,12): T=[''.join(p) for p in it.product('ab',repeat=L)][::(1 if L<11 else 2**(L-10))]; m=sum(min(pair(s,0),pair(s,1))>best(s) for s in T); print(f'two-letter strings of length {L}: both greedy orders miss the best on {m} of {len(T)} ({m/len(T):.1%})')
else:
    p,q=int(sys.argv[1]),int(sys.argv[2]); W=sorted({w for w in open('/usr/share/dict/web2').read().split() if re.fullmatch('[a-z]{4,16}',w)})[p::q]; r=[0]*4
    for w in W:
        r[0]+=1
        if len(parts(w))==0: continue
        o=best(w)
        if o<len(w)-1: r[1]+=1; r[2]+=pair(w,0)==o; r[3]+=min(pair(w,0),pair(w,1))==o; print('MISS',w) if min(pair(w,0),pair(w,1))>o else None
    print('PART',*r)
