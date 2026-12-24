import sys; from own import *; from itertools import product
n=int(sys.argv[1]); sets=int(sys.argv[2]); seed=int(sys.argv[3]); R=40
BL=list(D); base=np.stack([K[b] for b in BL])
W=np.array([w for w in product(range(5),repeat=4) if sum(w)==4])/4; LAM=[.003,.03,.3,1.]
G=np.einsum('wb,bij->wij',W,base)
SUBS=[s for s in product((0,1),repeat=4) if sum(s)]; GS=np.stack([sum(s[i]*PR[b] for i,b in enumerate(BL)) for s in SUBS]); GS/=GS[:,:1,:1]
def batch(G,x,Y,lam):
    m=Y.mean(0); A=G[:,x][:,:,x]+lam*np.eye(len(x)); L=np.linalg.inv(A); a=L@(Y-m); P_=G[:,:,x]@a+m; l=Y-a/np.diagonal(L,axis1=1,axis2=2)[:,:,None]
    c=Y.shape[1]; s2=np.maximum(((Y-m)*a).sum((1,2))/(len(x)*c),1e-9); ev=-.5*len(x)*c*np.log(s2)-c*np.log(np.diagonal(np.linalg.cholesky(A),axis1=1,axis2=2)).sum(1)
    return P_,l,ev
def one(x,lab):
    c=lab.max()+1; Y=np.eye(c)[lab[x]]; y=lab[x]; o={}; sc={}; pr={}
    mem=lambda p:(lambda q:(q.__setitem__(x,y),q)[1])(p.copy())
    for b,k in K.items(): p,l=ridge(k,x,Y); pr[b]=p.argmax(1); sc[b]=loo(l,Y,y)
    cnt=np.bincount(y,minlength=c); t=np.full(N,cnt.argmax()); o['table']=mem(t); 
    sn=np.zeros(N,bool); sn[x]=1; u=np.bincount(lab[np.unique(x)],minlength=c); o['tab_least']=mem(np.full(N,u.argmin()))
    best=lambda ks,s=sc:max(ks,key=lambda b:s[b])
    w=best(K); o['pick']=pr[w]; o['pick+m']=mem(pr[w])
    for b in BL: o['1:'+b]=pr[best((b,'table'))]; o['1m:'+b]=mem(pr[best((b,'table'))]); o['only_m:'+b]=mem(pr[b])
    # exact LOO incl. mean: intercept as constant kernel
    ex={}
    for b,k in K.items(): p,l=ridge(k+1e4,x,Y-0*Y); ex[b]=loo(l,Y,y)
    # above ridge centres by m; constant kernel absorbs any offset so held-out label's effect through m vanishes
    o['pick_exactLOO+m']=mem(pr[best(K,ex)])
    SM=sum(PR[b]*N/D[b]**3 for b in D); SM=SM/SM[0,0]; p=ridge(SM,x,Y)[0].argmax(1); o['smooth']=p; o['smooth+m']=mem(p)
    P_,l,ev=batch(GS,x,Y,1e-2); s=[loo(z,Y,y) for z in l]; j=int(np.argmax(s)); o['subset+m']=mem(P_[j].argmax(1)) if s[j]>=sc['table'] else o['table']
    S_=[];E=[];MS=[];Q=[]
    for lam in LAM:
        P_,l,ev=batch(G,x,Y,lam); Q.append(P_.argmax(2)); E+=list(ev); S_+=[loo(z,Y,y) for z in l]; MS+=list(-((l-Y)**2).sum(2).mean(1))
    Q=np.concatenate(Q); 
    o['blendLOO+m']=mem(Q[int(np.argmax(S_))]) if max(S_)>=sc['table'] else o['table']
    o['blendMSE+m']=mem(Q[int(np.argmax(MS))]); o['blendEv+m']=mem(Q[int(np.argmax(E))])
    pure=[i for i in range(len(E)) if W[i%len(W)].max()==1]; o['pickEv+m']=mem(Q[max(pure,key=lambda i:E[i])])
    # ensemble: softmax of LOO mse over grid
    # nearest neighbour / class kernel: P(same label | class of x_i^-1 x_j) learned from the examples
    ux=np.unique(x); yy=lab[ux]; ty=typ[REL[np.ix_(ux,ux)]]; same=yy[:,None]==yy[None]; off=~np.eye(len(ux),dtype=bool); p0=(same[off].sum()+.5)/(off.sum()+1)
    lo=np.zeros(5)
    for q in range(1,5):
        mm=off&(ty==q); p=(same[mm].sum()+4*p0)/(mm.sum()+4); lo[q]=np.log(p/p0)
        # evidence against: ignore
    v=np.zeros((N,c)); tt=typ[REL[:,ux]]; np.add.at(v.T,yy,lo[tt].T); v+=np.log(np.bincount(yy,minlength=c)+.5)*.1; o['classvote+m']=mem(v.argmax(1)); val=np.round(K['3'],6); cl3=np.unique(val,return_inverse=True)[1].reshape(N,N); lo3=np.zeros(5); idc=cl3[0,0]; t3=cl3[np.ix_(ux,ux)]
    for q in range(5):
        if q==idc: continue
        mm=off&(t3==q); p=(same[mm].sum()+4*p0)/(mm.sum()+4); lo3[q]=np.log(p/p0)
    v3=np.zeros((N,c)); np.add.at(v3.T,yy,lo3[cl3[:,ux]].T); v3+=np.log(np.bincount(yy,minlength=c)+.5)*.1; o['vote_block3only+m']=mem(v3.argmax(1))
    acc={k:(v==lab).mean() for k,v in o.items()}; fixed=(np.where(sn,1,Q==lab)).mean(1); return acc,fixed
if __name__=='__main__':
    rec={}; Fx={}
    for s in range(sets):
        g=np.random.default_rng([seed,s]); A=famA(g); 
        for name,lab in A+famB(g)+famM(g)+famNat()+famC(g,A):
            a={}; f=0
            for _ in range(R):
                r,fx_=one(g.integers(N,size=n),lab); f=f+fx_/R
                for k,v in r.items(): a[k]=a.get(k,0)+v/R
            rec.setdefault(name,[]).append(a); Fx.setdefault((name[0],s),[]).append(f)
        ks=list(a)
    fam=lambda f:[[ [q[k] for k in ks] for q in rec[nm]] for nm in rec if nm[0]==f]
    print('n',n,'sets',sets)
    for f in 'ABMNC':
        X=np.array([v for nm in rec if nm[0]==f for v in [[ [q[k] for k in ks] for q in rec[nm]]]],dtype=object) if 0 else None
        per=np.array([[ np.mean([q[k] for nm in rec if nm[0]==f for q in rec[nm][len(rec[nm])//sets*s:len(rec[nm])//sets*(s+1)]]) for k in ks] for s in range(sets)])
        print('\nfamily',f); 
        for i,k in enumerate(ks): d=per[:,i]-per[:,ks.index('pick+m')]; print('  %-18s %.3f  set sd %.3f | minus pick+m %+.3f (se %.3f)'%(k,per[:,i].mean(),per[:,i].std(ddof=1),d.mean(),d.std(ddof=1)/sets**.5))
    print('\nby question type'); sh=['table','tab_least','pick','pick+m','1m:4','1m:5','1m:3','smooth+m','subset+m','blendLOO+m','blendMSE+m','blendEv+m','classvote+m']; print(' '*8,' '.join(sh))
    for nm in rec: print('%-8s'%nm,' '.join('%*.3f'%(len(k),np.mean([q[k] for q in rec[nm]])) for k in sh))
    h=sets//2; F=np.array([[np.mean(Fx[f,s],0) for s in range(sets)] for f in 'ABMNC']); lab_=[(tuple(W[i%len(W)]),LAM[i//len(W)]) for i in range(F.shape[2])]
    print('\nfixed blend (seen answers remembered), weights over 3,3\',4,5')
    for f in range(5): j=F[f,:h].mean(0).argmax(); print('ABMNC'[f],'tuned on half the sets',lab_[j],'scores on the others %.3f'%F[f,h:].mean(0)[j],'| hindsight best %.3f'%F[f].mean(0).max())
    j=F[:2,:h].mean((0,1)).argmax(); print('tuned on A and B together',lab_[j],'A %.3f B %.3f'%tuple(F[:2,h:].mean(1)[:,j]))
    np.savez('rivals_n%d_s%d.npz'%(n,seed),F=F)
