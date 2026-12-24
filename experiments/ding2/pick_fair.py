"""PICK with the fair single-form rival: one form plus the table, chosen the same way.  python3 pick_fair.py [trained WEIGHTFILE x4]   trained: the forms are not hand-made but the mean final state of a trained network over 24,000 questions sorted by ITS OWN answers (costs runs, no labels); questions drawn anew"""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from blocks import PR,T,N,e
torch.set_default_dtype(torch.double); g=torch.Generator().manual_seed(33); NS=(10,20,40,80,160); D={'3':3,"3'":3,'4':4,'5':5}; I=torch.eye(N)
def closure(gs):
    S={e}
    while True:
        U=S|{int(T[a,b]) for a in S for b in gs}
        if U==S: return frozenset(S)
        S=U
SUB=sorted({closure((a,b)) for a in range(N) for b in range(N)},key=lambda s:(len(s),sorted(s)))
def label(H,left):
    l=torch.full((N,),-1); k=0
    for x in range(N):
        if l[x]<0:
            for h in H: l[T[x,h] if left else T[h,x]]=k
            k+=1
    return l
PART=[label(H,s) for H in SUB for s in (True,False) if 1<len(H)<60]
K={b:PR[b]*N/D[b]**2 for b in D}
if sys.argv[1:2]==['trained']:
    torch.set_default_dtype(torch.float); from carry import states,prod,linear; K={}; g=torch.Generator().manual_seed(34); q=torch.randint(N,(24000,4),generator=g)
    for f in sys.argv[2:]:
        w=torch.load(f); h=states(w,q)[3]; a=linear(h,w[5]).argmax(1); M=torch.stack([h[a==c].mean(0) for c in range(N)]).double(); M-=M.mean(0); X=M@M.T; K[f.split('/')[-1][:-3]]=X/X.diagonal().mean(); print(f.split('/')[-1],'right %.3f'%(a==prod(T,q,0,4)).float().mean())
    torch.set_default_dtype(torch.double)
FORMS=list(K); K['table']=I.clone(); SM=sum(PR[b]*N/D[b]**3 for b in D); SM=SM/float(SM[0,0])
def ridge(k,x,Y,lam=1e-2):
    m=Y.mean(0); A=k[x][:,x]+lam*torch.eye(len(x)); L=torch.linalg.inv(A); a=L@(Y-m); return k[:,x]@a+m, Y-a/L.diagonal()[:,None]
def learners(x,lab):
    c=int(lab.max())+1; Y=torch.eye(c)[lab[x]]; y=lab[x]; r={}; out={}
    for b,k in K.items():
        p,l=ridge(k,x,Y); r[b]=(p.argmax(1),(l.argmax(1)==y).double().mean()+1e-3*(-((l-Y)**2).sum(1).mean()))
    t=torch.full((N,),int(torch.bincount(y).argmax())); t[x]=y; out['table']=t
    out['pick']=r[max(r,key=lambda b:r[b][1])][0]; o=[r[b][0] for b in FORMS]; out.update({'only '+b:r[b][0] for b in FORMS} if len(sys.argv)>1 else {}); out.update({'table+'+b:r[max((b,'table'),key=lambda z:r[z][1])][0] for b in FORMS}); out['oracle']=max(o,key=lambda p:(p==lab).sum()); out['smooth']=ridge(SM,x,Y)[0].argmax(1)
    V=torch.zeros(N,c)
    for q in PART:
        k=int(q.max())+1; C=torch.zeros(k,c).index_put_((q[x],y),torch.ones(len(x)),accumulate=True)
        if ((C>0).sum(1)<=1).all() and ((C>0).sum(0)<=1).all(): s=t.clone(); seen=C.sum(1)>0; s[seen[q]]=C.argmax(1)[q[seen[q]]]; V+=torch.eye(c)[s]*2.**(-k)
    out['search']=V.argmax(1) if V.sum()>0 else t
    return out
if __name__=='__main__':
    print('subgroups',len(SUB),'(must be 59) | orders',sorted({len(h) for h in SUB})); Q=[]
    for n in (2,3,4,5,6,10,12):
        S=[H for H in SUB if len(H)==n]
        for left in (True,False): Q.append(('A order %d %s'%(n,'left' if left else 'right'),label(S[int(torch.randint(len(S),(1,),generator=g))],left)))
    for b in ('3','4','5'):
        for i in range(4): Q.append(('B block %s no %d'%(b,i),torch.unique((PR[b]@torch.randn(N,5,generator=g)).argmax(1),return_inverse=True)[1]))
    for i in (10,11,12,13): Q.append(('C shuffled '+Q[i][0][2:],Q[i][1][torch.randperm(N,generator=g)]))
    M={}
    for name,lab in Q:
        for n in NS:
            z={}
            for _ in range(40):
                for k,v in learners(torch.randint(N,(n,),generator=g),lab).items(): z[k]=z.get(k,0)+(v==lab).double().mean().item()/40
            for k,v in z.items(): M.setdefault((name[0],n,k),[]).append(v)
            if n==40: print('%-22s n=40 '%name,' '.join('%s %.2f'%t for t in z.items()),flush=True)
    for f in 'ABC':
        for n in NS: print('mean',f,'n=%d'%n,' '.join('%s %.3f'%(k,sum(M[f,n,k])/len(M[f,n,k])) for k in ['table','pick']+['table+'+b for b in FORMS]))
