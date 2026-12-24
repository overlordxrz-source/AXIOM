"""MANY: the task of cross.py for many networks at once (GPU if there is one). A library, used by the experiments that follow CROSS1. Every network has its own weights, circle, questions, order; nothing is shared but the clock.
Networks are stacked: x,k,out (M,59,64) a (M,256,128) ab (M,256) b (M,64,256) bb (M,64). Same sizes, start distribution, loss, AdamW as cross.py. Self-test: python3 many.py (one update against torch's own AdamW on the CPU, and a wrong update that must be noticed)."""
import torch,math
P,D,W=59,64,256
DEV='mps' if torch.backends.mps.is_available() else 'cpu'
KEYS=('x','k','a','ab','b','bb','out')
def fresh(seed):
    """starting weights exactly as cross.py draws them for this seed, with its circle"""
    import torch.nn as nn
    g=torch.Generator().manual_seed(seed); torch.manual_seed(seed); cyc=torch.randperm(P,generator=g)
    x=nn.Embedding(P,D); k=nn.Embedding(P,D); a=nn.Linear(2*D,W); b=nn.Linear(W,D); out=nn.Linear(D,P,bias=False)
    return dict(x=x.weight.data,k=k.weight.data,a=a.weight.data,ab=a.bias.data,b=b.weight.data,bb=b.bias.data,out=out.weight.data),cyc
def stack(L,dev=None): return {n:torch.stack([w[n] for w in L]).to(dev or DEV) for n in KEYS}
def forward(w,xi,ki,loops,every=False):
    """xi,ki: (M,B) symbols and steps -> scores (M,B,59), or a list of all loops"""
    M=torch.arange(xi.shape[0],device=xi.device)[:,None]; h=w['x'][M,xi]; qa=torch.baddbmm(w['ab'][:,None],w['k'][M,ki],w['a'][:,:,D:].transpose(1,2)); ah=w['a'][:,:,:D].transpose(1,2); bt=w['b'].transpose(1,2); o=[]; ot=w['out'].transpose(1,2)
    for _ in range(loops):
        h=h+torch.baddbmm(w['bb'][:,None],torch.relu(qa+torch.bmm(h,ah)),bt)
        if every: o.append(torch.bmm(h,ot))
    return o if every else torch.bmm(h,ot)
def ce(o,y): return (torch.logsumexp(o,-1)-o.gather(-1,y[...,None])[...,0]).mean(-1)   # one number per network
class Adam:
    """AdamW as in torch (decoupled decay), written out so that every network has its own clock and can be switched off"""
    def __init__(s,w,lr=1e-3,b1=.9,b2=.98,eps=1e-8): s.lr,s.b1,s.b2,s.eps=lr,b1,b2,eps; s.m={n:torch.zeros_like(v) for n,v in w.items()}; s.v={n:torch.zeros_like(v) for n,v in w.items()}; s.t=torch.zeros(len(w['x']),device=w['x'].device,dtype=w['x'].dtype)
    def step(s,w,g,wd,on=None):
        """wd: number or (M,) ; on: (M,) of 0/1, networks with 0 stay as they are"""
        M=len(s.t); on=torch.ones(M,device=s.t.device) if on is None else on; s.t=s.t+on; wd=torch.as_tensor(wd,dtype=s.t.dtype,device=s.t.device).expand(M)
        c1=1-s.b1**s.t.clamp(min=1); c2=1-s.b2**s.t.clamp(min=1)
        for n in w:
            z=(M,)+(1,)*(w[n].dim()-1); o=on.view(z)
            s.m[n]=torch.where(o>0,s.b1*s.m[n]+(1-s.b1)*g[n],s.m[n]); s.v[n]=torch.where(o>0,s.b2*s.v[n]+(1-s.b2)*g[n]**2,s.v[n])
            new=w[n]*(1-s.lr*wd.view(z))-s.lr*(s.m[n]/c1.view(z))/((s.v[n]/c2.view(z)).sqrt()+s.eps); w[n]=torch.where(o>0,new,w[n]).detach()
def grads(w,f):
    w={n:v.detach().requires_grad_() for n,v in w.items()}; l=f(w); g=torch.autograd.grad(l.sum(),[w[n] for n in w]); return l.detach(),dict(zip(w,g))
X_,K_=torch.meshgrid(torch.arange(P),torch.arange(1,P),indexing='ij'); X_=X_.flatten(); K_=K_.flatten(); LO=K_<=8
def questions(cyc,sp,direct):
    """as in cross.py: which places are given is the same for every network; returns training (x,k,y) and unseen (x,k,y)"""
    hi=torch.where(~LO)[0]; hi=hi[torch.randperm(len(hi),generator=torch.Generator().manual_seed(77000+sp))]; tr=torch.cat([torch.where(LO)[0],hi[:direct]]); te=hi[direct:]; A=cyc[(X_+K_)%P]; Y=cyc[X_]
    return (Y[tr],K_[tr],A[tr]),(Y[te],K_[te],A[te])
if __name__=='__main__':
    import torch.nn as nn
    class Net(nn.Module):
        def __init__(s):
            super().__init__(); s.x=nn.Embedding(P,D); s.k=nn.Embedding(P,D); s.a=nn.Linear(2*D,W); s.b=nn.Linear(W,D); s.out=nn.Linear(D,P,bias=False)
        def forward(s,x,k,loops):
            h=s.x(x); q=s.k(k)
            for _ in range(loops): h=h+s.b(torch.relu(s.a(torch.cat([h,q],-1))))
            return s.out(h)
    def gaps(dev,kind):
        """largest difference of any weight between this file and torch's own layers and AdamW, after 20 updates and after one update too many"""
        S=[201,202,203]; L=[fresh(s) for s in S]; w={n:v.to(kind) for n,v in stack([l[0] for l in L],dev).items()}; Q=[questions(l[1],11,2000) for l in L]; tr=[torch.stack([q[0][i] for q in Q]).to(dev) for i in range(3)]; ad=Adam(w); nets=[]
        for s in S: torch.manual_seed(s); nets.append(Net().to(kind))
        assert all(torch.equal(nets[i].x.weight.data.float(),L[i][0]['x']) and torch.equal(nets[i].out.weight.data.float(),L[i][0]['out']) for i in range(3)),'start differs from cross.py'
        ops=[torch.optim.AdamW(n.parameters(),lr=1e-3,weight_decay=1.,betas=(.9,.98)) for n in nets]; up=lambda w:grads(w,lambda w:ce(forward(w,tr[0],tr[1],2),tr[2]))
        for it in range(20):
            l,g=up(w); ad.step(w,g,1.)
            for i,n in enumerate(nets): ops[i].zero_grad(); nn.functional.cross_entropy(n(Q[i][0][0],Q[i][0][1],2),Q[i][0][2]).backward(); ops[i].step()
        f=lambda w:max((w[a][i].cpu().double()-b.data.double()).abs().max().item() for i,n in enumerate(nets) for a,b in(('x',n.x.weight),('k',n.k.weight),('a',n.a.weight),('ab',n.a.bias),('b',n.b.weight),('bb',n.b.bias),('out',n.out.weight)))
        e=f(w); l,g=up(w); ad.step(w,g,1.); return e,f(w),{n:v.cpu().double() for n,v in w.items()}
    e,bad,ref=gaps('cpu',torch.float64); print('CPU, 64 bits: largest difference of any weight after 20 updates %.1e (must be tiny); after one update too many %.1e (must be large)'%(e,bad)); assert e<1e-9 and bad>1e-4
    e2,_,c32=gaps('cpu',torch.float32); e3,_,m32=gaps(DEV,torch.float32); far=lambda a,b:max((a[n]-b[n]).abs().max().item() for n in a)
    print('32 bits against 64 bits after 21 updates: CPU %.1e, %s %.1e (rounding alone; both must be alike)'%(far(c32,ref),DEV,far(m32,ref))); assert far(m32,ref)<5*far(c32,ref)
