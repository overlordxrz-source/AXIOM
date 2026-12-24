import torch,itertools
from torch.nn.functional import cross_entropy as ce
torch.set_num_threads(1); OUT='/private/tmp/claude-501/s/578582102183/scratchpad/review_method/'
E=[p for p in itertools.permutations(range(5)) if sum(p[i]>p[j] for i in range(5) for j in range(i))%2==0]; ix={p:i for i,p in enumerate(E)}
T=torch.tensor([[ix[tuple(a[b[i]] for i in range(5))] for b in E] for a in E]); INV=torch.tensor([[int(T[a,b])==ix[(0,1,2,3,4)] for b in range(60)].index(True) for a in range(60)])
def pr(q,i,j):
    y=q[:,i]
    for k in range(i+1,j): y=T[y,q[:,k]]
    return y
def short(q,y,at,h):
    q=q.clone(); y=y.clone(); y[:h]=pr(q[:h],at,at+2); e=torch.full((h,4),60); e[:,at:at+2]=q[:h,at:at+2]; q[:h]=e; return q,y
def step(w,h): return h+torch.relu(h@w[1].T+w[2])@w[3].T+w[4]
def start(w,q): return w[0][q+torch.arange(4)*61].flatten(1)@w[6].T
def run(w,q,L):
    S=[start(w,q)]
    for _ in range(L): S.append(step(w,S[-1]))
    return S
def on(w,h,k):
    for _ in range(k): h=step(w,h)
    return end(w,h).argmax(1)
def end(w,h): return h@w[5].T
def swap(q,x,y,g):
    """another question with the same product over places x..y-1 but other symbols there; the rest the same.  Returns it."""
    r=q.clone(); n=len(q)
    r[:,x]=T[q[:,x],rnd(n,g)]      # new first symbol, never the old one
    p=pr(q,x,y); t=INV[r[:,x]]                          # last symbol makes the product right
    for k in range(x+1,y-1): r[:,k]=torch.randint(60,(n,),generator=g)
    z=r[:,x]
    for k in range(x+1,y-1): z=T[z,r[:,k]]
    r[:,y-1]=T[INV[z],p]; return r
ID=ix[(0,1,2,3,4)]; NON=torch.tensor([i for i in range(60) if i!=ID])
def rnd(n,g): return NON[torch.randint(59,(n,),generator=g)]
def used(w,L,seed=8,n=3000,N=40000,short_at=None):
    """class-mean move, own code; returns {(step,pair):used}"""
    g=torch.Generator().manual_seed(seed+1000); Q=torch.randint(60,(N,4),generator=g); q=torch.randint(60,(n,4),generator=g); HS=run(w,Q,L); hs=run(w,q,L); R={}
    for i in range(1,L):
        for nm,(x,y) in SEG.items():
            Y=pr(Q,x,y); c=torch.bincount(Y,minlength=60)[:,None]; M=torch.zeros(60,HS[i].shape[1]).index_add_(0,Y,HS[i])/c; old=pr(q,x,y); new=T[old,rnd(n,g)]; a=on(w,hs[i]+M[new]-M[old],L-i)
            t=new
            if x: t=T[pr(q,0,x),t]
            if y<4: t=T[t,pr(q,y,4)]
            R[i,nm]=(a==t).float().mean().item()
    return R
SEG={'ab':(0,2),'bc':(1,3),'cd':(2,4),'abc':(0,3),'bcd':(1,4)}
def acc(w,L,n=4000):
    g=torch.Generator().manual_seed(5); q=torch.randint(60,(n,4),generator=g); y=pr(q,0,4); o=[(end(w,run(w,q,L)[-1]).argmax(1)==y).float().mean().item()]
    for at in(0,1,2): a,b=short(q,y,at,n); o.append((end(w,run(w,a,L)[-1]).argmax(1)==b).float().mean().item())
    return o   # four symbols, ab, bc, cd short
def brief(w,L):
    u=used(w,L); return 'acc4/ab/bc/cd '+' '.join('%.2f'%x for x in acc(w,L))+' used1 '+' '.join('%s %.2f'%(k,u[1,k]) for k in('ab','bc','cd'))
