"""Own A5, own projectors, own learners. usage own.py MODE"""
import numpy as np, itertools
P=[p for p in itertools.permutations(range(5)) if sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0]
ix={p:i for i,p in enumerate(P)}; N=60
T=np.array([[ix[tuple(a[b[i]] for i in range(5))] for b in P] for a in P]); e=ix[tuple(range(5))]
inv=np.array([int(np.where(T[g]==e)[0][0]) for g in range(N)])
# irreps by explicit character: classes via conjugation
cl=-np.ones(N,int); k=0
for g in range(N):
    if cl[g]<0:
        cl[T[T[np.arange(N),g],inv]]=k; k+=1
assert k==5
def fix(g): return sum(P[g][i]==i for i in range(5))
c5=[g for g in range(N) if fix(g)==0]; phi=(1+5**.5)/2; fa=cl[c5[0]]
fx=np.array([fix(g) for g in range(N)])
typ=np.array([{5:0,1:1,2:2,0:3}[f] for f in fx]); typ[(typ==3)&(cl!=fa)]=4   # e, double transp, 3cycle, 5a, 5b
CH={'3':[3,-1,0,phi,1-phi],"3'":[3,-1,0,1-phi,phi],'4':[4,0,1,-1,-1],'5':[5,1,-1,0,0],'1':[1,1,1,1,1]}
D={'3':3,"3'":3,'4':4,'5':5}
REL=T[inv][:,:]  # REL[g,h]=g^-1 h
PR={r:np.array(c)[typ[REL]]*c[0]/N for r,c in CH.items()}
for r in PR: assert np.allclose(PR[r]@PR[r],PR[r])
assert np.allclose(sum(PR.values()),np.eye(N))
K={b:PR[b]*N/D[b]**2 for b in D}; K['table']=np.eye(N)
def closure(gs):
    S={e}
    while True:
        U=S|{int(T[a,b]) for a in S for b in gs}
        if U==S: return frozenset(S)
        S=U
SUB=sorted({closure((a,b)) for a in range(N) for b in range(N)},key=lambda s:(len(s),sorted(s)))
def label(H,left):
    l=-np.ones(N,int);k=0
    for x in range(N):
        if l[x]<0:
            for h in H: l[T[x,h] if left else T[h,x]]=k
            k+=1
    return l
def ridge(k,x,Y,lam=1e-2):
    m=Y.mean(0); A=k[np.ix_(x,x)]+lam*np.eye(len(x)); L=np.linalg.inv(A); a=L@(Y-m); return k[:,x]@a+m, Y-a/np.diag(L)[:,None]
def loo(l,Y,y): return (l.argmax(1)==y).mean()-1e-3*((l-Y)**2).sum(1).mean()
def famA(g): return [('A%d%s'%(n,'LR'[1-s]),label(S[g.integers(len(S))],bool(s))) for n in (2,3,4,5,6,10,12) for S in [[H for H in SUB if len(H)==n]] for s in (1,0)]
def famB(g,m=4): return [('B'+b,np.unique((PR[b]@g.normal(size=(N,5))).argmax(1),return_inverse=True)[1]) for b in ('3',"4",'5') for _ in range(m)]
def famM(g,m=12): # mixed random functions over all blocks, equal power per block
    return [('M',np.unique((sum(PR[b]/D[b]*w for b,w in zip(D,g.dirichlet(np.ones(4))**.5))@g.normal(size=(N,5))).argmax(1),return_inverse=True)[1]) for _ in range(m)]
def famNat(): # natural questions
    a=np.array(P); return [('Ncyc',typ.copy()),('Nfix',np.unique(fx,return_inverse=True)[1]),('Nimg0',a[:,0].copy()),('Npair',np.unique(np.minimum(a[:,0],a[:,1])*5+np.maximum(a[:,0],a[:,1]),return_inverse=True)[1]),('Nmax01',np.maximum(a[:,0],a[:,1])-1),('Nsum',np.unique((a[:,0]+a[:,1])%5,return_inverse=True)[1]),('Nexc',np.unique((a>np.arange(5)).sum(1),return_inverse=True)[1])]
def famC(g,A): return [('C',l[g.permutation(N)]) for n,l in A if n[1:3] in('10','12')]
if __name__=='__main__':
    print('subgroups',len(SUB))
    for n in (2,3,4,5,6,10,12):
        S=[H for H in SUB if len(H)==n]; out=[]
        for H in S:
            for s in (True,False):
                Y=np.eye(60//n)[label(H,s)]; Y=Y-Y.mean(0); out.append([round(((PR[b]@Y)**2).sum()/(Y**2).sum(),3) for b in D])
        print('order',n,'count',len(S),'power in 3,3\',4,5:',set(map(tuple,out)), 'dims',[round(np.linalg.matrix_rank(PR[b]@Y)) for b in D])
    g=np.random.default_rng(1)
    B=famB(g,200)
    for b in ('3','4','5'):
        r=[]
        for n,l in B:
            if n=='B'+b: Y=np.eye(l.max()+1)[l]; Y=Y-Y.mean(0); r.append([((PR[c]@Y)**2).sum()/(Y**2).sum() for c in D])
        print('B',b,'share of label power',np.mean(r,0).round(2))
