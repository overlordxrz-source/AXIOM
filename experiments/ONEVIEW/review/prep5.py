from core import *
t0=time.time(); n=5;N=32;B=views(n);W=worlds(B,n);V=len(B);print(V,time.time()-t0,flush=True)
K=json.load(open(A+r"\BESTVIEWS\views_5.json")); reps=[k['f'] for k in K]
F=np.array([[(f>>x)&1 for x in range(N)] for f in reps],np.int16); price=Pricer(n)
pr=np.stack([np.concatenate([price(f[W[i:i+8000]]) for i in range(0,V,8000)]) for f in F]); print('priced',time.time()-t0,flush=True)
m=pr.min(1); num=(pr==m[:,None]).sum(1)
print('agree price',sum(m[i]==K[i]['best'] for i in range(len(K))),'N',sum(num[i]==K[i]['N'] for i in range(len(K))),len(K))
np.savez('prep5.npz',B=B,pr=pr,F=F)
def maps(f,g):  # number of affine one-to-one S with g(Sx)=f(x)
    rows=np.array([[s] for s in range(N) if g[s]==f[0]],np.uint8)  # images of points 0..2^k-1
    for k in range(5):
        if len(rows)==0: return 0
        tgt=f[1<<k:2<<k]; new=[]
        cnt=0
        for d in range(1,N):
            im=rows^d; ok=(g[im]==tgt).all(1)&~(rows[:,:1]==im).any(1)
            if k==4: cnt+=ok.sum()
            else: new.append(np.concatenate([rows[ok],im[ok]],1))
        if k==4: return int(cnt)
        rows=np.concatenate(new)
AG=32*31*30*28*24*16; size=[]
for i,f in enumerate(F):
    f=f.astype(np.uint8); a=maps(f,f); b=maps(f,1-f) if f.sum()==16 else 0
    size.append(2*AG//(a+b) if b else 2*AG//a)
size=np.array(size,float); print('sum of kind sizes - (2^32-2) =',size.sum()-(2**32-2),time.time()-t0)
np.savez('prep5.npz',B=B,pr=pr,F=F,size=size)
