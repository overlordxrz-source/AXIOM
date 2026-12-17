"""Best on-wheel agreement: exact-circle lower bounds by hand-built maps plus local search, then the same maps through the real bodies."""
import sys; sys.path.insert(0,sys.argv[1]); from lib import *
def agree(raw,f,law): return (f[raw]==law(f[:,None],f[None])).mean()
L=dict(none=lambda a,b:(a+b)%N,y=lambda a,b:(a-b)%N,z=lambda a,b:(-a-b)%N)
H=dict(y=lambda a,b:(a+b+24)%N,z=lambda a,b:(a+b+24)%N)
zz,dd=raw_false('Z2xZ24'),raw_false('D24')
f=np.array([2*(a%24)+(a//24) for a in I])
print('built map f(i,j)=2i+j. exact circle agreement: Z2xZ24',{c:agree(zz,f,L[c]) for c in L},'D24',{c:agree(dd,f,L[c]) for c in L})
f2=np.array([(2*(a%24) if a<24 else (1+2*(-a%24))%48) for a in I]); print('D24 reflected map',{c:agree(dd,f2,L[c]) for c in L})
# local search over injective maps (swaps), from built and random starts
def climb(raw,law,f,rng,T=20000):
    f=f.copy(); s=agree(raw,f,law); t=.004
    for k in range(T):
        i,j=rng.integers(N,size=2); f[i],f[j]=f[j],f[i]; n=agree(raw,f,law)
        if n>=s or rng.random()<np.exp((n-s)/(t*(1-k/T)+1e-9)): s=n
        else: f[i],f[j]=f[j],f[i]
    return s
rng=np.random.default_rng(0)
I2=I[:,None]
for nm,raw,law,st in (('Z2xZ24 none',zz,L['none'],f),('D24 none',dd,L['none'],f),('D24 y',dd,L['y'],f),('half on sub',(I2-I)%N,H['y'],I),('half on neg',(-I2-I)%N,H['z'],I),('none on sub',(I2-I)%N,L['none'],I),('positive control: undo on sub, from 6 swaps',(I2-I)%N,L['y'],None)):
    if st is None:
        st=I.copy()
        for _ in range(6): i,j=rng.integers(N,size=2); st[i],st[j]=st[j],st[i]
    print(nm,'start %.3f'%agree(raw,st,law),'anneal from start %.3f'%climb(raw,law,st,rng),'from random %.3f'%climb(raw,law,rng.permutation(N),rng),flush=True)
with torch.no_grad():
  for t in ('Z2xZ24','D24'):
    for s in (5601,5602):
        p=np.random.default_rng(s*10+dict(Z2xZ24=1,D24=3)[t]).permutation(N); U=np.empty(N); U[p]=f/N; T=table(t,s); g,v,u=split(s); o=[]
        for b in range(5500,5508):
            q,R=body(b); a=answers(q,R['back'][0],'none',q.table(torch.tensor(U,dtype=torch.float32)))==T; o.append((round(a[v].mean(),3),round(a[u].mean(),3)))
        print('real bodies, built symbols',t,s,'(validation, scored) by body',o)
