"""WAIT1 (24 December 2026, exploratory): does a TUNED network still wait before it gets unseen questions, if the rule is harder?
Question (a,b) -> a*b, opaque symbols, 60 x 60 table, half of it seen.  Worlds: circle (addition mod 60) | a5 (even permutations of five things, order matters) | none (scrambled answers: control, must never be learned).
Network and optimiser as in tuned_check.py, two loops.  Stop rule: if a5, at its own best setting, waits less than 2 times, this candidate is dropped.
python3 wait1.py grid|fresh OUT WORLD ..."""
import sys,itertools,torch
from torch.nn.functional import cross_entropy as ce,embedding,linear
torch.set_num_threads(1); N=60
def table(w):
    if w=='a4z5':   # order matters, but the group is solvable: even rearrangements of four things x addition mod 5
        ev=lambda p:sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0
        G=[(p,z) for p in itertools.permutations(range(4)) if ev(p) for z in range(5)]; ix={g:i for i,g in enumerate(G)}
        return torch.tensor([[ix[tuple(a[0][b[0][i]] for i in range(4)),(a[1]+b[1])%5] for b in G] for a in G])
    if w!='a5': return torch.tensor([[(a+b)%N for b in range(N)] for a in range(N)])
    ev=lambda p:sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0
    G=[p for p in itertools.permutations(range(5)) if ev(p)]; ix={p:i for i,p in enumerate(G)}
    return torch.tensor([[ix[tuple(a[b[i]] for i in range(5))] for b in G] for a in G])
def run(world,seed,wd,lr,cap,frac=.5,loops=2):
    g=torch.Generator().manual_seed(2*10**6+seed); T=table(world); na,nb,nc=(torch.randperm(N,generator=g) for _ in range(3)); o=torch.randperm(N*N,generator=g)
    A,B=o//N,o%N; C=nc[T[A,B]]; A,B=na[A],nb[B]
    if world=='none': C=C[torch.randperm(N*N,generator=g)]
    m=int(frac*N*N); a,b,c,ua,ub,uc=A[:m],B[:m],C[:m],A[m:],B[m:],C[m:]
    r=lambda *s,z=1.:(torch.randn(*s,generator=g)*z).requires_grad_(); u=lambda n,k:((torch.rand(n,k,generator=g)*2-1)/k**.5).requires_grad_()
    w=[r(N,64),r(N,64),u(256,128),r(256,z=.05),u(64,256),r(64,z=.03),u(N,64)]
    def f(x,k):
        h=embedding(x,w[0]); e=embedding(k,w[1])
        for _ in range(loops): h=h+linear(torch.relu(linear(torch.cat([h,e],1),w[2],w[3])),w[4],w[5])
        return linear(h,w[6])
    opt=torch.optim.AdamW(w,lr=lr,weight_decay=wd,betas=(.9,.98)); s95=None; ac=0
    for n in range(1,cap+1):
        j=torch.randperm(m,generator=g)[:m//2]; opt.zero_grad(); ce(f(a[j],b[j]),c[j]).backward(); opt.step()
        if n%10==0:
            with torch.no_grad(): sa=(f(a,b).argmax(1)==c).float().mean().item(); ac=(f(ua,ub).argmax(1)==uc).float().mean().item()
            if s95 is None and sa>=.95: s95=n
            if ac>=.95: return s95,n,ac,sa
    return s95,None,ac,sa
if __name__=='__main__':
    how,out,jobs=sys.argv[1],open(sys.argv[2],'a'),sys.argv[3:]
    for J in jobs:   # world:seed:decay:step:cap[:loops]
        w,s,d,l,c,*z=J.split(':'); z=int(z[0]) if z else 2; a,b,ac,sa=run(w,int(s),float(d),float(l),int(c),loops=z); print(how,'|',w,'| loops',z,'| seed',s,'| decay',d,'| step',l,'| seen95',a,'| unseen95',b,'| end unseen %.3f seen %.3f'%(ac,sa),file=out,flush=True)
