"""HIST (24 December 2026, exploratory): are the inner pictures left by different practice the same picture under renamed symbols, and can one network use the other's?
Practice as in cross.py/origin.py: 59 symbols on a hidden circle, eight loops, after loop j the answer must be the symbol j steps on (steps of MU places), full batch, step size .001, decay .1, until 99% in every loop.
python3 hist.py OUT SEEDS(a-b) MU MU ...
1. wave: strongest wave of the read-out table along the circle.
   Changed after a trial on four networks: six rounds, each place held out once; renaming forecast = receiver's step / donor's step (first forecast, ratio of the strongest waves, was wrong).
2. swap: donor state after loop 3 at place p is carried by a LINEAR map into the receiver, which then goes on for its own remaining loops and must give ITS right answers (3+1 to 8 steps on). Map fitted on 40 places, tested on the 19 others.
   The donor's place p stands for the receiver's place m*p; every m = 1..29 is tried (sign is free for a linear map). Forecast: only m with donor wave = m * receiver wave (mod 59, up to sign) works.  Controls: untrained donor; donor with shuffled places."""
import sys,torch,torch.nn as nn
torch.set_num_threads(1); P,D,W=59,64,256; ce=nn.CrossEntropyLoss()
class Net(nn.Module):
    def __init__(s):
        super().__init__(); s.x=nn.Embedding(P,D); s.k=nn.Embedding(P,D); s.a=nn.Linear(2*D,W); s.b=nn.Linear(W,D); s.out=nn.Linear(D,P,bias=False)
    def go(s,h,n):
        q=s.k(torch.zeros(len(h),dtype=torch.long)); o=[]; H=[]
        for _ in range(n): h=h+s.b(torch.relu(s.a(torch.cat([h,q],-1)))); H.append(h); o.append(s.out(h))
        return o,H
def practise(seed,mu,train=True):
    cyc=torch.randperm(P,generator=torch.Generator().manual_seed(seed)); torch.manual_seed(seed); n=Net(); j=torch.arange(P); y=[cyc[(j+mu*i)%P] for i in range(1,9)]; t=0
    opt=torch.optim.AdamW(n.parameters(),lr=1e-3,weight_decay=.1,betas=(.9,.98))
    while train:
        o,_=n.go(n.x(cyc),8)
        if t%100==0 and min((a.argmax(-1)==b).float().mean().item() for a,b in zip(o,y))>=.99 or t==5000: break
        opt.zero_grad(); (sum(ce(a,b) for a,b in zip(o,y))/8).backward(); opt.step(); t+=1
    M=n.out.weight.detach()[cyc]; F=torch.arange(1,30)[:,None]*torch.arange(P)*2*torch.pi/P; z=((torch.cos(F)@M)**2).sum(1)+((torch.sin(F)@M)**2).sum(1); return dict(n=n,cyc=cyc,mu=mu,t=t,wave=int(z.argmax())+1,share=(z.max()/z.sum()).item(),seed=seed)
def learn(net,cyc,mu,lr,cap=3000):
    n=Net(); n.load_state_dict(net.state_dict()); j=torch.arange(P); y=[cyc[(j+mu*i)%P] for i in range(1,9)]; opt=torch.optim.AdamW(n.parameters(),lr=lr,weight_decay=.1,betas=(.9,.98))
    for t in range(cap+1):
        o,_=n.go(n.x(cyc),8)
        if t%10==0 and min((a.argmax(-1)==b).float().mean().item() for a,b in zip(o,y))>=.99: return t
        opt.zero_grad(); (sum(ce(a,b) for a,b in zip(o,y))/8).backward(); opt.step()
    return cap
def swap(A,B,m,shuf=False,L=3,folds=6):
    return sum(swap1(A,B,m,shuf,L,i,folds) for i in range(folds))/folds
def swap1(A,B,m,shuf,L,fold,folds):
    """donor A into receiver B; returns share right of B's own remaining answers on held-out places"""
    p=torch.arange(P); g=torch.Generator().manual_seed(9); test=torch.randperm(P,generator=g)[fold::folds]; fit=torch.tensor([i for i in range(P) if i not in set(test.tolist())])
    with torch.no_grad():
        HA=A['n'].go(A['n'].x(A['cyc']),L)[1][-1]; q=(m*p)%P; HB=B['n'].go(B['n'].x(B['cyc'][q]),L)[1][-1]
        if shuf: HA=HA[torch.randperm(P,generator=g)]
        ma,mb=HA[fit].mean(0),HB[fit].mean(0); X,Y=HA[fit]-ma,HB[fit]-mb; lam=1e-2*(X**2).sum()/len(fit); G=torch.linalg.solve(X.T@X+lam*torch.eye(D),X.T@Y); h=(HA[test]-ma)@G+mb
        o,_=B['n'].go(h,8-L); return sum((o[i].argmax(-1)==B['cyc'][(q[test]+B['mu']*(L+i+1))%P]).float().mean().item() for i in range(8-L))/(8-L)
if __name__=='__main__':
    o=open(sys.argv[1],'a'); a,b=map(int,sys.argv[2].split('-')); N=[]
    for mu in map(int,sys.argv[3:]):
        for s in range(a,b+1): N.append(practise(s,mu)); z=N[-1]; print('NET steps of',mu,'seed',s,'updates',z['t'],'wave',z['wave'],'share %.2f'%z['share'],file=o,flush=True)
    for A in N:   # transfer: chain with twice the practised step (near), and with 14 or 2 (near for another history); from scratch as rival; each at its best of three step sizes
        for mu2 in (2,14,22): print('TRANSFER practised',A['mu'],'seed',A['seed'],'new steps',mu2,'| updates at step size .001 .003 .01: practised',*[learn(A['n'],A['cyc'],mu2,l) for l in(.001,.003,.01)],'| from scratch',*[learn(practise(A['seed'],1,False)['n'],A['cyc'],mu2,l) for l in(.001,.003,.01)],'| practice cost',A['t'],file=o,flush=True)
    raw=practise(999,1,False)
    for A in N:
        for B in N:
            if A is B: continue
            r=[swap(A,B,m) for m in range(1,30)]; m=(B['mu']*pow(A['mu'],-1,P))%P; m=min(m,P-m); best=max(range(29),key=lambda i:r[i])+1
            print('SWAP donor',A['mu'],A['seed'],'wave',A['wave'],'receiver',B['mu'],B['seed'],'wave',B['wave'],'| no renaming %.2f | predicted m %d: %.2f | best m %d: %.2f | mean of the other m %.2f | untrained donor %.2f | shuffled donor %.2f'%(r[0],m,r[m-1],best,r[best-1],(sum(r)-r[m-1])/28,swap(raw,B,m),swap(A,B,m,True)),file=o,flush=True)
