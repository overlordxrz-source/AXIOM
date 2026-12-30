"""Rebuild both halves from the same files with (a) the same counts, to prove the rebuild is exact, (b) other fair charges, (c) larger inputs. Also: near-copies between halves."""
import sys,os,hashlib,time,numpy as np
sys.path.insert(0,'experiments/SWITCH1'); import choices as c
from multiprocessing import Pool
def split2(a,k):                       # same method, a second test charged for every element that is not below the pivot
    b,q,n=a,k,0
    while len(b)>1:
        p=sorted((b[0],b[len(b)//2],b[-1]))[1]; l=[x for x in b if x<p]; g=[x for x in b if x>p]; n+=3+2*len(b)-len(l); e=len(b)-len(l)-len(g)
        if q<len(l): b=l
        elif q<len(l)+e: break
        else: b,q=g,q-len(l)-e
    return n
def shifts(t,p):                       # horspool without the charge of 1 per shift
    m=len(p); sh={x:m-1-i for i,x in enumerate(p[:-1])}; n,i=m,0
    while i<=len(t)-m:
        j=m-1
        while j>=0:
            n+=1
            if t[i+j]!=p[j]: break
            j-=1
        if j<0: break
        i+=sh.get(t[i+m-1],m)
    return n
def one(a):
    f,p=a
    try: raw=open(p,'rb').read()
    except OSError: return None
    if len(raw)<16384: return None
    h=hashlib.sha256(raw).hexdigest(); seed=int(h[:12],16); box=[]; oq,oh=c.quick,c.horspool
    c.quick=lambda a,k=None:(box.append(split2(a,k)) if k is not None else 0,oq(a,k))[1]
    c.horspool=lambda t,p:(box.append(shifts(t,p)),oh(t,p))[1]
    r=np.random.default_rng(seed); rows=[q for _ in range(40) for q in c.questions(raw,r)]; c.quick,c.horspool=oq,oh
    s=np.random.default_rng(seed+1); big=[]
    for _ in range(12):                # smallest k with n from 400 to 6400
        n=int(round(np.exp(s.uniform(np.log(400),np.log(6400))))); o=int(s.integers(0,len(raw)-n+1)); a=list(raw[o:o+n]); k=min(n,int(round(np.exp(s.uniform(0,np.log(n)))))); u=np.bincount(a)
        big.append((c.heap(a,k),c.quick(a,k-1),split2(a,k-1),n,len(set(a)),u.max()/n,k))
    ch={hash(raw[i:i+32]) for i in range(0,len(raw)-32) if raw[i]*7+raw[i+1]*13+raw[i+2]*31&63==5 and len(set(raw[i:i+32]))>8}
    return f,h,rows,box,big,ch
def files(half):
    L={f:[] for f in ('code','text','binary')}
    for R in c.ROOTS:
        for d,ds,fs in os.walk(R):
            if any(s in d.lower() for s in c.SKIP): ds[:]=[]; continue
            for f in fs:
                e=os.path.splitext(f)[1].lower(); h=hashlib.sha256(f.lower().encode()).hexdigest()
                if e in c.FIELD and int(h,16)%2==half: L[c.FIELD[e]].append((h,e,os.path.join(d,f)))
    J=[]
    for f,ps in L.items():
        n={}; k=0
        for h,e,p in sorted(ps):
            try: ok=16384<=os.path.getsize(p)<65536
            except OSError: continue
            if ok and n.get(e,0)<90: n[e]=n.get(e,0)+1; J.append((f,p)); k+=1
            if k==c.FILES*5//4: break
    return J
if __name__=='__main__':
    os.environ['PYTHONHASHSEED']='0'; t0=time.time(); H=[]
    for half,name in enumerate(('practice','test')):
        J=files(half)
        with Pool(8) as P: res=[x for x in P.imap(one,J,4) if x]
        seen,n,keep=set(),{},[]
        for x in res:
            if x[1] in seen or n.get(x[0],0)>=c.FILES: continue
            seen.add(x[1]); n[x[0]]=n.get(x[0],0)+1; keep.append(x)
        Z=np.load(f'results/SWITCH1/{name}.npz'); 
        for p in ('smallest k','find text'):
            C=np.array([list(q[1].values()) for x in keep for q in x[2] if q[0]==p],float); print(name,p,'rebuild identical:',C.shape==Z[p+'|cost'].shape and np.array_equal(C,Z[p+'|cost']))
        box=np.array([x[3] for x in keep]); np.savez_compressed(f'results/SWITCH1/review/alt_{name}.npz',split2=box[:,0::2].ravel(),skip2=box[:,1::2].ravel(),big=np.array([x[4] for x in keep]).reshape(-1,7),bigfile=np.repeat(np.arange(len(keep)),12)+1)
        H.append((seen,{x[1]:x[5] for x in keep},{x[1]:x[0] for x in keep}))
        print(name,n,f'{time.time()-t0:.0f} s',flush=True)
    a,b=H; pool=set().union(*a[1].values()); print('test files whose contents are in practice:',len(a[0]&b[0]))
    sh={h:len(v&pool)/max(len(v),1) for h,v in b[1].items()}
    for t in (.3,.5,.8): print(f'test files with over {t:.0%} of their 32-byte pieces in practice:',{f:sum(sh[h]>t for h in sh if b[2][h]==f) for f in ('code','text','binary')})
    np.save('results/SWITCH1/review/share.npy',np.array(list(sh.values())))   # in the order of the test files
