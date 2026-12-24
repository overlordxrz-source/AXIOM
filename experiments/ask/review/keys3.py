# KEYS world, corrected: each arm asks the key with most remaining weight (a "no" halves that key's weight).
# (keys.py had a fault: it went round all keys even when the key was certain. Its figures are discarded.)
import random,heapq
P=31;B=12
def f2(n): return 1.0 if n==1 else 1.5 if n==2 else 1+f2(n//2)
def bill(w,key,bits):
    h=[(-x,i,k,0) for i,(k,x) in enumerate(w)];heapq.heapify(h);q=0
    while True:
        x,i,k,r=heapq.heappop(h); q+=1
        if k==key and bits[r]: return q+f2(2**(B-r-1))
        if r+1<B: heapq.heappush(h,(x/2,i,k,r+1))
        elif k==key: return q+1
        if not h: return q
allk=[(x,y) for x in range(P) for y in range(P)]
def dom(kind,rng,n):
    a=[rng.randrange(1,P) for _ in 'xy'];b=[rng.randrange(P) for _ in 'xy'];c=(rng.randrange(P),rng.randrange(P))
    us=[rng.sample(range(P),n) for _ in 'xy']
    for d in range(n):
        u=(us[0][d],us[1][d])
        yield u,(tuple((a[i]*u[i]+b[i])%P for i in (0,1)) if kind=='relation' else c if kind=='constant' else (rng.randrange(P),rng.randrange(P)))
def norm(w): s=sum(x for _,x in w); return [(k,x/s) for k,x in w]
def mix(ws): return [(ws[0][1][i][0],sum(l*w[i][1] for l,w in ws)) for i in range(P*P)]
def run(kind,seed,n=12):
    rng=random.Random(seed);seen=[];out=[]
    for u,k in dom(kind,rng,n):
        bits=[rng.random()<.5 for _ in range(B)]
        sh=allk[:];rng.shuffle(sh);U=[(t,1/P/P) for t in sh]
        ks=[s[1] for s in seen];S=set(ks)
        if not seen: ws=[U,U,U,U,U]
        else:
            st=norm([(t,1e-12+ks.count(t)) for t in sh])
            ed=norm([(t,1e-12+sum((t[0]==s[0])!=(t[1]==s[1]) for s in ks)) for t in sh])
            store=mix([(1/3,U),(1/3,st),(1/3,ed)])
            cnt=norm([(t,(sum(s[0]==t[0] for s in ks)+1/P)*(sum(s[1]==t[1] for s in ks)+1/P)) for t in sh])
            cnt=mix([(.5,U),(.5,cnt)])
            rel=U
            if len(seen)>=2:
                # fit on the first two; trust = share of later domains it foretold
                g=[]
                (u1,k1),(u2,k2)=seen[0],seen[1];ab=[]
                for i in (0,1):
                    a=(k1[i]-k2[i])*pow(u1[i]-u2[i],-1,P)%P;ab.append((a,(k1[i]-a*u1[i])%P))
                fo=lambda u:tuple((ab[i][0]*u[i]+ab[i][1])%P for i in (0,1))
                ok=all(fo(v)==kk for v,kk in seen)
                if ok: rel=mix([(.5,U),(.5,norm([(t,1e-12+(t==fo(u))) for t in sh]))])
            av=norm([(t,1e-12+(all(t[0]!=s[0] and t[1]!=s[1] for s in ks))) for t in sh]); av=mix([(.02,U),(.98,av)])
            ws=[U,store,cnt,rel,av]
        out.append([bill(w,k,bits) for w in ws]+[f2(2**B)]);seen.append((u,k))
    return out
R=300
print("mean questions per object: fresh, stored + one-word edits, word counts, relation, never-the-same-word-again, told key | domains 3-12, then sum of all 12")
for kind in ('constant','relation','re-dealt'):
    rs=[run(kind,s) for s in range(R)]
    m=lambda lo,hi:[round(sum(r[d][a] for r in rs for d in range(lo,hi))/R,1) for a in range(6)]
    print(kind,[round(x/10,1) for x in m(2,12)],m(0,12),flush=True)
print("proved floor for any arm that does not know the key: %.1f"%((2*P*P+1)/2))
