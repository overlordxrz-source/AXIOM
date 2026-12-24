import sys; from own import *; from itertools import product
from scipy.cluster.vq import kmeans2
Z=np.load('kernels.npz'); F={k:Z[k] for k in Z.files}
B_={'3':['left_509_3','left_506_3','left_508_3','left_601_3','left_604_3','block_3_1','block_3_2'],"3'":['left_501_3','left_502_3','left_510_3','left_605_3','mid_501_3','mid_512_3'],'4':['mid_603_3','left_504_3','mid_601_3'],'5':['block_5_3_30000','ab+bc_614_3']}
W=np.array([w for w in product(range(5),repeat=4) if sum(w)==4])/4
off=~np.eye(N,dtype=bool); CL={}
for k,x in F.items():
    c,l=kmeans2(x[off][:,None],np.quantile(x[off],[.05,.3,.5,.75,.95])[:,None],minit='matrix'); m=np.zeros((N,N),int); m[off]=l; CL[k]=m
def vote(cl,x,lab,c):
    ux=np.unique(x); yy=lab[ux]; t=cl[np.ix_(ux,ux)]; o=~np.eye(len(ux),dtype=bool); same=yy[:,None]==yy[None]; p0=(same[o].sum()+.5)/(o.sum()+1); lo=np.zeros(5)
    for q in range(5): mm=o&(t==q); lo[q]=np.log((same[mm].sum()+4*p0)/(mm.sum()+4)/p0)
    v=np.zeros((N,c)); np.add.at(v.T,yy,lo[cl[:,ux]].T); return (v+np.log(np.bincount(yy,minlength=c)+.5)*.1).argmax(1)
def one(fs,x,lab):
    c=lab.max()+1; Y=np.eye(c)[lab[x]]; y=lab[x]; o={}; sc={}; pr={}
    mem=lambda p:(lambda q:(q.__setitem__(x,y),q)[1])(p.copy())
    for b in fs+['table']:
        p,l=ridge(F[b] if b!='table' else np.eye(N),x,Y); pr[b]=p.argmax(1); sc[b]=loo(l,Y,y)
    best=lambda ks:max(ks,key=lambda b:sc[b]); o['table']=mem(np.full(N,np.bincount(y).argmax()))
    o['pick']=pr[best(fs+['table'])]; o['pick+m']=mem(o['pick'])
    for i,b in enumerate(fs): o['1:%d'%i]=pr[best([b,'table'])]; o['1m:%d'%i]=mem(o['1:%d'%i]); o['vote%d'%i]=mem(vote(CL[b],x,lab,c))
    base=np.stack([F[b] for b in fs]); bs=(-9,None)
    for lam in (.003,.03,.3,1.):
        G=np.einsum('wb,bij->wij',W,base); m=Y.mean(0); L=np.linalg.inv(G[:,x][:,:,x]+lam*np.eye(len(x))); a=L@(Y-m); P_=G[:,:,x]@a+m; l=Y-a/np.diagonal(L,axis1=1,axis2=2)[:,:,None]
        s=(l.argmax(2)==y).mean(1)-1e-3*((l-Y)**2).sum(2).mean(1); j=s.argmax()
        if s[j]>bs[0]: bs=(s[j],P_[j].argmax(1))
        if lam==.03: o['blend equal+m']=mem(P_[[i for i in range(len(W)) if (W[i]==.25).all()][0]].argmax(1))
    o['blendLOO+m']=mem(bs[1]) if bs[0]>=sc['table'] else o['table']
    return {k:(v==lab).mean() for k,v in o.items()}
mode,reps,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rows=[]
for s in range(reps):
    g=np.random.default_rng([seed,s,9])
    if mode=='author': fs=['left_509_3','left_501_3','mid_603_3','block_5_3_30000']
    elif mode=='different': fs=[str(g.choice(B_[b])) for b in B_]
    elif mode=='same': b=['3',"3'"][s%2]; fs=[str(z) for z in g.choice(B_[b],4,replace=False)]
    r={}
    for nm,lab in famA(g)+famB(g):
        for _ in range(40):
            for k,v in one(fs,g.integers(N,size=40),lab).items(): r[nm[0],k]=r.get((nm[0],k),0)+v/40/(14 if nm[0]=='A' else 12)
    ks=[k for f,k in r if f=='A']; rows.append([[r[f,k] for k in ks] for f in 'AB']); print(s,fs,'A pick-best single %+.3f B %+.3f'%tuple(r[f,'pick']-max(r[f,'1:%d'%i] for i in range(4)) for f in 'AB'),flush=True)
X=np.array(rows); print('mode',mode,'reps',reps)
for fi,f in enumerate('AB'):
    A=X[:,fi]; print(f,' '.join('%s %.3f'%(k,A[:,i].mean()) for i,k in enumerate(ks)))
    for m in ('','m'):
        p=A[:,ks.index('pick'+('+m' if m else ''))]; q=[A[:,ks.index('1%s:%d'%(m,i))] for i in range(4)]; b=max(range(4),key=lambda i:q[i].mean()); d=p-q[b]
        print('  %s pick minus best single position (%d) %+.3f sd over reps %.3f range %+.3f..%+.3f | minus best single within each rep %+.3f'%('remember' if m else 'as is   ',b,d.mean(),d.std(ddof=1),d.min(),d.max(),(p-np.max(q,0)).mean()))
