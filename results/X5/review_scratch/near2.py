"""Exploratory: saved bodies, fresh relabelings/splits (7701, 7702), registered align+snap with fresh starts. Modes: plan | run"""
import sys; sys.path.insert(0,sys.argv[1]); from lib import *; import time
from experiments import x5_run as XR, x5_pilot as P, x4b_run as B, x2_groups as G
def swap(raw,k,seed):
    """k disjoint 2x2 Latin swaps: rows a,a+24, columns b,b+24. Stays a Latin square."""
    R=raw.copy(); c=np.random.default_rng(seed).permutation(576)[:k]
    for a,b in zip(c//24,c%24):
        i=np.ix_([a,a+24],[b,b+24]); R[i]=R[i][:,::-1]
    return R
def z3z16():      # (a,x)(b,y)=(a+(-1)^x b, x+y), a mod 3, x mod 16
    return np.array([[((i//16+(-1)**(i%16)*(j//16))%3)*16+(i%16+j%16)%16 for j in I] for i in I])
def make(name,s):
    law,k=(name.split('~')+['0'])[:2]; raw=z3z16() if law=='Z3:Z16' else LAW[law](I[:,None],I); R=swap(raw,int(k),s+int(k)) if int(k) else raw
    p=np.random.default_rng(s*10+7).permutation(N); return R,apply_perm(R,p),apply_perm(raw,p)
JOBS=[]
for b in ():
    for n in ('add~12','add~18','add~40','sub~18'): JOBS+=[(n,7701,b,j,PLACE[n[:3]]) for j in range(3)]
for s in ():
    for b in range(5500,5508): JOBS+=[('sub',s,b,j,'y') for j in range(3)]
JOBS+=[(n,7701,b,j,'none') for b in (5500,5501,5504,5506) for n in ('add','add~2','add~5') for j in range(3)]
if sys.argv[2]=='plan':
    for n,s in dict.fromkeys((j[0],j[1]) for j in JOBS):
        R,T,T0=make(n,s); g,v,u=split(s); lat=all(len(set(r))==N for r in T) and all(len(set(r))==N for r in T.T)
        # quadrangle-type test: T0 laws are isotopic to Z48, so R isotopic to a group iff R[i,j]-structure closes; test via normalised loop associativity
        L=np.empty((N,N),int); rp=np.argsort(R[:,0]); cp=np.argsort(R[0]); L=R[rp][:,cp]; e=R[0,0]   # principal loop isotope
        ri={R[i,0]:i for i in range(N)}; ci={R[0,j]:j for j in range(N)}; Q=np.array([[R[ri[a],ci[b]] for b in range(N)] for a in range(N)])
        assoc=float((Q[Q[:,:,None],I[None,None]]==Q[I[:,None,None],Q[None]]).mean())
        print(n,s,'Latin',lat,'altered cells %.4f'%(T!=T0).mean(),'altered validation %d of 307 -> ceiling of intended answer %.4f'%((T!=T0)[v].sum(),(T==T0)[v].mean()),'scored ceiling %.4f'%(T==T0)[u].mean(),'loop associativity %.3f (1 = isotopic to a group)'%assoc)
else:
    with open(sys.argv[1]+'/near2.jsonl','x') as out:
        cur=None
        for n,s,b,j,c in JOBS:
            t0=time.time(); q,Rs=body(b); R,T,T0=make(n,s)
            if cur!=b:
                m=G.Net(N); 
                with torch.no_grad():
                    for x,y in zip(m.body_parameters(),q.net.body_parameters(),strict=True): x.copy_(y)
                for p in m.parameters(): p.requires_grad_(False)
                cur=b
            M=P.Composed(m,Rs['back'][0],XR.SLOT[c]); a,E=B.align(M,T,s,j+10*(b-5500)+500); z,U=XR.snap(M,q,T,s,E)
            with torch.no_grad(): A=answers(q,Rs['back'][0],c,q.table(torch.tensor(U)))
            print(json.dumps(dict(name=n,target=s,body=b,start=j,comp=c,val=a['val'],ran=a['ran'],pol=z['polished']['val'],unm=z['polished']['unmirrored'],agrees_unaltered=float((A==T0).mean()),on_altered_says_unaltered=float((A==T0)[T!=T0].mean()) if (T!=T0).any() else None,U=[float(x) for x in U],sec=round(time.time()-t0,1))),file=out,flush=True)
