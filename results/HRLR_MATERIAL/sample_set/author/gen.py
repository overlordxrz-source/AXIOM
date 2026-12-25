# instance search. pair weight >0 = saving if split, <0 = extra cost if split. maximise total over split pairs
import random, itertools, sys, json
def best(n,E):
    b=None;cnt=0;arg=None
    for m in range(1<<(n-1)):
        v=sum(w for (a,c),w in E.items() if ((m>>a)^(m>>c))&1)
        if b is None or v>b: b=v;cnt=1;arg=m
        elif v==b: cnt+=1
    return b,cnt,arg
def local(n,E,rng,T=200):
    vals=[]
    adj=[[] for _ in range(n)]
    for (a,c),w in E.items(): adj[a].append((c,w));adj[c].append((a,w))
    for _ in range(T):
        s=[rng.randrange(2) for _ in range(n)]
        while 1:
            g=[sum((w if s[a]==s[c] else -w) for c,w in adj[a]) for a in range(n)]
            k=max(range(n),key=lambda i:g[i])
            if g[k]<=0: break
            s[k]^=1
        vals.append(sum(w for (a,c),w in E.items() if s[a]!=s[c]))
    return vals
def free(n,E):   # any number of groups, all set partitions
    L=[[] for _ in range(n)]
    for (a,c),w in E.items(): L[max(a,c)].append((min(a,c),w))
    best_=[-10**9,None,0]
    lab=[0]*n
    def rec(i,k,v):
        if i==n:
            if v>best_[0]: best_[0]=v;best_[1]=lab[:];best_[2]=1
            elif v==best_[0]: best_[2]+=1
            return
        for x in range(k+1):
            lab[i]=x
            rec(i+1,max(k,x+1),v+sum(w for a,w in L[i] if lab[a]!=x))
    rec(0,0,0)
    return best_
key=lambda a,b:(min(a,b),max(a,b))
def fe(f): return [key(f[i],f[(i+1)%len(f)]) for i in range(len(f))]
def cert(E,F):
    odd=[frozenset(f) for f in F if sum(E[e]>0 for e in f)%2]
    A={e:abs(w) for e,w in E.items()}
    G=[]
    for f in odd: G.append((min(A[e] for e in f),f,'single'))
    for f,g in itertools.combinations(odd,2):
        sh=f&g
        if sh:
            a=min(A[e] for e in sh); b=min(A[e] for e in f-g)+min(A[e] for e in g-f)
            G.append((min(a,b),f|g,'pair' if max(min(A[e] for e in f),min(A[e] for e in g))<a<b else 'pairx'))
    bestb=(0,())
    for r in range(1,4):
        for c in itertools.combinations(G,r):
            if all(not(x[1]&y[1]) for x,y in itertools.combinations(c,2)):
                s=sum(x[0] for x in c)
                if s>bestb[0]: bestb=(s,c)
    naive=set()
    for f in odd: naive.add(min(f,key=lambda e:A[e]))
    return bestb,len(odd),sum(A[e] for e in naive)
TOP={
 'grid34':(12,[[0,1,5,4],[1,2,3,7,6,5],[4,5,9,8],[5,6,10,9],[6,7,11,10]]),
 'ladder5':(10,[[0,1,6,5],[1,2,7,6],[2,3,8,7],[3,4,9,8]]),
 'ring9':(9,[[0,1,2],[0,2,3,8],[3,4,7,8],[4,5,6,7]]),
}
def search(top,rng,tries,maxodd,lo,hi):
    n,F=TOP[top]; F=[fe(f) for f in F]; ed=sorted({e for f in F for e in f}); out=[]
    for _ in range(tries):
        E={e:rng.randint(lo,hi)*(1 if rng.random()<.6 else -1) for e in ed}
        (b,c),no,nv=cert(E,F)
        if no!=maxodd or not any(x[2]=='pair' for x in c) or nv==b: continue
        P=sum(w for w in E.values() if w>0)
        v,cnt,arg=best(n,E)
        if cnt!=1 or P-v!=b: continue
        vals=local(n,E,rng)
        out.append((sum(x==v for x in vals)/len(vals),v,P,b,nv,len(set(vals)),E,c))
    out.sort(key=lambda t:t[0]); return n,F,ed,out
if __name__=='__main__':
    for top,odd,t,sd in(('grid34',4,6000,1),('grid34',3,6000,2),('ladder5',3,4000,3),('ring9',3,4000,4)):
        n,F,ed,o=search(top,random.Random(sd),t,odd,3,14)
        print(top,'nodes',n,'pairs',len(ed),'odd',odd,'found',len(o))
        for x in o[:4]: print('  hit rate %.2f best %d plus %d lost %d naive %d localvalues %d free %s'%(x[:6]+(free(n,x[6])[0] if n<11 else '-',)),{str(k):v for k,v in x[6].items()},[(y[0],y[2],sorted(y[1])) for y in x[7]])
