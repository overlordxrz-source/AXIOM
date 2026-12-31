from core import *
n=4;N=16;B=views(n);W=worlds(B,n);V=len(B);F=((np.arange(1<<N)[:,None]>>np.arange(N))&1).astype(np.int16)
T=Pricer(n)(F); w=1<<np.arange(N)
pr=np.stack([T[F[:,p]@w] for p in W],1); m=pr.min(1); best=pr==m[:,None]; num=best.sum(1)
# kinds by union: apply random generators
lab=np.arange(1<<N); X=np.arange(N); gens=[X^1<<0]+[X^(1<<i) for i in range(4)]+[X^(((X>>i)&1)<<j) for i in range(4) for j in range(4) if i!=j]
im=[F[:,s]@w for s in gens]+[(1<<N)-1-np.arange(1<<N)]
while 1:
    o=lab.copy()
    for g in im: lab=np.minimum(lab,lab[g]); 
    for g in im: np.minimum.at(lab,g,lab.copy())
    if (o==lab).all(): break
reps=[r for r in np.unique(lab) if r]; print(V,len(reps),'kinds')
tot=sh=ex=0; tw=[0,0]; ot=[0,0]; allf=0; P={}; worst=0
for r in reps:
    sz=(lab==r).sum(); c=(best&best[r]).sum(1); e=((pr+pr[r]).min(1)-m-m[r])/(m+m[r]); u=lab>0; u=u.copy(); u[[r,65535-r]]=False
    tot+=sz*u.sum(); sh+=sz*(c[u]>0).sum(); ex+=sz*e[u].sum()
    for q in reps:
        a=lab==q; worst=max(worst,abs(c[a].mean()-num[r]*num[q]/V)); P[r,q]=((c>0)&a&u).sum()/(a&u).sum()
print('all pairs share',sh/tot,'extra',ex/tot,'lemma max dev',worst)
size={r:(lab==r).sum() for r in reps}; tot=sum(size.values())
print('twins (f by lot)',sum(size[r]*P[r,r] for r in reps)/tot)
for r in reps:
    near=[q for q in reps if q!=r]; d=[abs(np.log(num[q]/num[r])) for q in near]; mm=min(d); c=[q for q,x in zip(near,d) if x<mm+1e-9]
    print(r,'size',size[r],'N',num[r],'twin %.3f'%P[r,r],'nearest all ties:',[(int(q),int(num[q]),round(float(P[r,q]),3)) for q in c])
a=b=0
for r in reps:
    q=[x for x in reps if x!=r]; d=np.array([abs(np.log(num[x]/num[r])) for x in q]); c=[x for x,y in zip(q,d) if y<d.min()+1e-9]; s=np.array([size[x] for x in c],float)
    a+=size[r]*P[r,r]; b+=size[r]*(s@[P[r,x] for x in c])/s.sum()
print('n4 twins',a/tot,'nearest-N controls',b/tot)
