# own executor and own path code (Floyd-Warshall style), own maps (own generator, seeds 9e5+)
import sys, random, itertools, numpy as np
lang=sys.argv[1]; NS=int(sys.argv[2]); R=np.load(f'/Users/overlord/Projects/AXIOM/scratch/maps/kinds_{lang}.npz')['rows']
SG={'full':'=<>','wide':'=[]','equal':'='}[lang]; KD=[(1,'sum')]+[(d,g) for d in (2,3,4) for g in ('sum','max','min')]
OPS=[lambda x,y:x+y,lambda x,y:x-y,lambda x,y:x*y,max,min]
def num(e,a,b):
    L=(a,b,0,1)
    if e<4: return L[e]
    e-=4; return OPS[e//16](L[e//4%4],L[e%4])
def mk(d,rs):                       # 7 hubs in a ring with chords, 20ish cells with exactly d exits
    H=7; n=H+(20,20,14,11)[d-1]; M=[[None]*n for _ in range(n)]
    def put(i,j): M[i][j]=M[j][i]=rs.randint(1,9)
    for i in range(H): put(i,(i+1)%H); put(i,(i+2)%H)
    for c in range(H,n):
        for h in rs.sample(range(H),d): put(c,h)
    for h in range(H):                                       # hubs keep at least 6 exits, so they are never the target
        while sum(x is not None for x in M[h])<6: put(h,rs.choice([x for x in range(H) if x!=h and M[h][x] is None]))
    return M
def best(M,alive,g):
    n=len(M); INF=float('inf'); bad=-INF if g=='min' else INF
    D=[[bad if M[i][j] is None else M[i][j] for j in range(n)] for i in range(n)]
    for k in alive:
        for i in alive:
            for j in alive:
                if g=='sum': v=D[i][k]+D[k][j]; D[i][j]=min(D[i][j],v)
                elif g=='max': v=max(D[i][k],D[k][j]); D[i][j]=min(D[i][j],v)
                else: v=min(D[i][k],D[k][j]); D[i][j]=max(D[i][j],v)
    return D
def apply(rule,M,g):
    o,c,acts=rule; M=[r[:] for r in M]; n=len(M); alive=set(range(n))
    for v in range(n):
        N=[j for j in range(n) if M[v][j] is not None]; k=len(N)
        if not {'=':k==c,'<':k<c,'>':k>c,'[':k<=c,']':k>=c}[SG[o]]: continue
        for e in acts:
            N=[j for j in range(n) if M[v][j] is not None]
            if e>=84:
                if e-84<len(N): j=N[e-84]; M[v][j]=M[j][v]=None
            else:
                for x,y in itertools.combinations(N,2):
                    w=num(e,M[v][x],M[v][y])
                    if w<0: return None
                    w=min(w,10**6); old=M[x][y]; w=w if old is None else (max if g=='min' else min)(w,old); M[x][y]=M[y][x]=w
        for j in range(n): M[v][j]=M[j][v]=None
        alive.discard(v)
    return M,alive
cache={}
def ok(rule,k):
    d,g=KD[k]; gone=0
    if k not in cache: cache[k]=[(m,best(m,range(len(m)),g)) for m in (mk(d,random.Random(900000+100*k+i)) for i in range(3))]
    for M,D0 in cache[k]:
        r=apply(rule,M,g)
        if r is None or len(r[1])<max(4,len(M)/5): return False
        D=best(r[0],sorted(r[1]),g); gone+=1-len(r[1])/len(M)
        if any(D[i][j]!=D0[i][j] for i in r[1] for j in r[1] if i!=j): return False
    return gone/3>=.2
rs=random.Random(900001); act=list(range(88))
for k in range(10):
    L=sorted({(int(x[1]),int(x[2]),tuple(int(z) for z in x[5:5+x[4]])) for x in R[R[:,0]==k]}); S=set(L)
    a=rs.sample(L,min(NS,len(L))); good=sum(ok(r,k) for r in a); badl=[r for r in a if not ok(r,k)][:3]
    near=[]
    while len(near)<NS:
        o,c,p=rs.choice(L); w=rs.randrange(2+len(p)); p=list(p)
        if w==0: o=rs.randrange(len(SG))
        elif w==1: c=rs.randrange(5)
        elif rs.random()<.7 and p[w-2]>=4 and p[w-2]<84: e=p[w-2]-4; p[w-2]=4+16*rs.randrange(5)+e%16
        else: p[w-2]=rs.choice(act)
        r=(o,c,tuple(p))
        if r not in S: near.append(r)
    nb=[r for r in near if ok(r,k)]; rd=[(rs.randrange(len(SG)),rs.randrange(5),tuple(rs.choice(act) for _ in range(rs.randrange(3)))) for _ in range(NS)]; rd=[r for r in rd if r not in S]; rb=[r for r in rd if ok(r,k)]
    print(lang,'kind',k,KD[k],f'listed: {good}/{len(a)} sound on my maps',badl,f'| near misses accepted {len(nb)}/{len(near)}',nb[:4],f'| random unlisted accepted {len(rb)}/{len(rd)}',flush=True)
