"""Every method written again and really run, step by step, on random data; compared with problems.questions (same draws)."""
import sys, math, heapq, numpy as np
sys.path.insert(0,'experiments/SWITCH2'); sys.path.insert(0,'results/SWITCH2/review'); sys.argv=['x','y','more']
import problems as C
def msort(a,less):
    runs=[[x] for x in a]; t=m=0
    while len(runs)>1:
        o=[]
        for i in range(0,len(runs)-1,2):
            l,r=runs[i],runs[i+1]; z=[]; p=q=0
            while p<len(l) and q<len(r):
                b,c=less(r[q],l[p]); t+=c
                if b: z.append(r[q]); q+=1
                else: z.append(l[p]); p+=1
            z+=l[p:]+r[q:]; m+=len(z); o.append(z)
        if len(runs)%2: o.append(runs[-1])
        runs=o
    return runs[0],t,m
def lt(x,y): return x<y,1
def ltw(x,y):
    c=0
    for u,v in zip(x,y):
        c+=1
        if u!=v: return u<v,c
    return False,c
def kar(a,b):   # digit products, digit additions; school additions inside the small cases counted apart
    if len(a)<len(b): a,b=b,a
    n,m=len(a),len(b)
    if m<=8: return n*m,0
    if n>=2*m: x=kar(a[:m],b); y=kar(a[m:],b); return x[0]+y[0],x[1]+y[1]+m
    h=(n+1)//2
    if m<=h: x=kar(a[:h],b); y=kar(a[h:],b); return x[0]+y[0],x[1]+y[1]+m
    x,y,z=kar(a[:h],b[:h]),kar(a[h:],b[h:]),kar([0]*(h+1),[0]*(h+1)); return x[0]+y[0]+z[0],x[1]+y[1]+z[1]+8*h
def mine(raw,r):
    U=lambda a,b:int(round(math.exp(r.uniform(math.log(a),math.log(b))))); cut=lambda n:(lambda o:raw[o:o+n])(int(r.integers(0,len(raw)-n+1))); two=lambda n:[int(x) for x in np.frombuffer(cut(2*n),'<u2')]; out={}
    p,q,s,t=(U(4,40) for _ in range(4)); a=cut(p*q); b=cut(q*s); A=[list(a[i*q:i*q+q]) for i in range(p)]; Bm=[list(b[i*s:i*s+s]) for i in range(q)]
    f=sum(1 for i in range(p) for k in range(q) for j in range(s))+p*s*t; AB=[[sum(A[i][k]*Bm[k][j] for k in range(q)) for j in range(s)] for i in range(p)]
    nz=lambda M:sum(x!=0 for R in M for x in R); out['three tables']=(f,q*s*t+p*q*t,nz(A)*s+nz(AB)*t,nz(Bm)*t+nz(A)*t)
    n,u,k=U(50,2000),U(5,500),U(5,500); i=[x%n for x in two(u)]; e=[x%n for x in two(2*k)]; plain=0; tot=0; look=0
    for x in i: plain+=1; tot+=n-x                                # change one place / repair all running totals from there
    for j in range(k): lo,hi=sorted(e[2*j:2*j+2]); plain+=hi-lo+1; look+=2
    out['sums of stretches']=(plain,tot+look,plain+u,n+2*tot+look)
    n=U(20,1500); a=two(n); c1=0; found=False
    for j in range(n):
        for l in range(j):
            c1+=1
            if a[l]==a[j]: found=True; break
        if found: break
    b,c,m=msort(a,lt); sc=0
    for j in range(1,n):
        sc+=1
        if b[j]==b[j-1]: break
    out['first repeat']=(c1,c+sc,c1,c+sc+m)
    x,y=U(8,300),U(8,300); g,h=kar([0]*x,[0]*y); out['long numbers']=(x*y,g+h,2*x*y,2*g+h)
    n,k=U(50,3000),U(2,200); a=two(n); keys=[a[int(j)] for j in r.integers(0,n,k//2)]+two(k-k//2); lin=0
    for x in keys:
        for z in a:
            lin+=1
            if z==x: break
    b,c,m=msort(a,lt)
    for x in keys:
        lo,hi=0,n
        while lo<hi:
            w=(lo+hi)//2; c+=1
            if b[w]<x: lo=w+1
            else: hi=w
        c+=1
    out['many lookups']=(lin,c,lin,c+m)
    n=U(20,1000); z=cut(n); cnt={}
    for x in z: cnt[x]=cnt.get(x,0)+1
    H=[(v,i) for i,v in enumerate(cnt.values())]; heapq.heapify(H); tot=0; i=1000
    while len(H)>1: x=heapq.heappop(H)[0]+heapq.heappop(H)[0]; tot+=x; heapq.heappush(H,(x,i)); i+=1
    if len(cnt)==1: tot=n
    b=1
    while 2**b<len(cnt): b+=1
    out['code a text']=(n*b+8*len(cnt),tot+16*len(cnt),n*b+8*len(cnt),tot+12*len(cnt))
    l,w,k=U(2,16),U(20,400),U(5,400); raww=cut(l*w); Wd=[raww[j*l:j*l+l] for j in range(w)]; keys=[Wd[int(j)] for j in r.integers(0,w,k)]; tree={}; steps=new=0
    for x in Wd:
        d=tree
        for ch in x:
            steps+=1
            if ch not in d: d[ch]={}; new+=1
            d=d[ch]
    for x in keys: steps+=l
    b,c,m=msort(Wd,ltw)
    for x in keys:
        lo,hi=0,w
        while lo<hi:
            q=(lo+hi)//2; t,k2=ltw(b[q],x); c+=k2
            if b[q]==x: break
            if t: lo=q+1
            else: hi=q
    out['word list']=(steps,c,steps+new,c+m)
    n=U(200,3000); z=cut(n); F=[];M=[];cf=cm=mv=0
    for x in z:
        for y in F:
            cf+=1
            if y==x: break
        else: F.append(x)
        for j,y in enumerate(M):
            cm+=1
            if y==x: mv+=j>0; del M[j]; break
        else: mv+=len(M)>0
        M.insert(0,x)
    out['list that reorders']=(cf,cm,cf,cm+mv)
    n=U(16,1000); z=bytearray(cut(n)); z[0]|=128; bits=bin(int.from_bytes(z,'big'))[3:]; ones=bits.count('1'); nz=sum(b>0 for b in z[1:]); out['powers']=(len(bits)+ones,254+8*(n-1)+nz,.8*len(bits)+ones,254+.8*8*(n-1)+nz)
    return out
bad={}; N=250
for s in range(N):
    g=np.random.default_rng(s); kind=[2,4,40,256][s%4]; raw=g.integers(0,kind,9000,dtype=np.uint8).tobytes(); a=C.questions(raw,np.random.default_rng(1000+s)); b=mine(raw,np.random.default_rng(1000+s))
    for p,c,_ in a:
        if not np.allclose(c,b[p]): bad.setdefault(p,[]).append((c,b[p]))
print('compared',N,'random cases of',len(b),'problems; disagreements',{p:(len(v),v[:2]) for p,v in bad.items()})
Z=np.load('results/SWITCH2/data2.npz')
c=Z['code a text|cost']; h=Z['code a text|half']==1
for w in(0,1):
    d=np.log2(c[h,2*w+1]/c[h,2*w]); print('code a text','AB'[w],'outer ring .4 to .8: first cheaper',int(((d>.4)&(d<=.8)).sum()),'second cheaper',int(((d<-.4)&(d>=-.8)).sum()))
