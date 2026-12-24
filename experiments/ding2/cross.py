"""CROSS: is the jump settled by the network (start and practice) or by which questions it is given? python3 cross.py STATE "SPLITS" DIRECT CAP LUCK [PRACTICE 0/1] [FOLDER to keep the weights]
SPLIT = which (place on the hidden circle, k) pairs are given, so the same set means the same thing for every network. Built from BRANCH: when is the moment of the jump decided? Copies of one network continue from update U with different random draws. If copies of one trunk jump at the same time and different trunks do not, the moment is settled at U.
python3 branch.py TRUNK U BRANCHES [CAP] [P1]   prints one line per branch with the visible state at U and the update of the jump (95% on unseen k>8), counted from the start.
Task as in pilot2.py (arm step). Random draws = which half of the training answers each update sees."""
import sys,time,copy,torch,torch.nn as nn
trunk=int(sys.argv[1]); splits=[int(z) for z in sys.argv[2].split()]; DIR=int(sys.argv[3]); CAP=int(sys.argv[4]); luck=int(sys.argv[5]); practice=int(sys.argv[6]) if len(sys.argv)>6 else 1; keep=sys.argv[7] if len(sys.argv)>7 else ""; PU=0; low=0.
torch.set_num_threads(1); g=torch.Generator().manual_seed(trunk); torch.manual_seed(trunk)
P=59; D=64; W=256; ce=nn.CrossEntropyLoss()
cyc=torch.randperm(P,generator=g); pos=torch.empty(P,dtype=torch.long); pos[cyc]=torch.arange(P)
def ans(x,k): return cyc[(pos[x]+k)%P]
class Net(nn.Module):
    def __init__(s):
        super().__init__(); s.x=nn.Embedding(P,D); s.k=nn.Embedding(P,D); s.a=nn.Linear(2*D,W); s.b=nn.Linear(W,D); s.out=nn.Linear(D,P,bias=False)
    def forward(s,x,k,loops):
        h=s.x(x); q=s.k(k); o=[]
        for _ in range(loops): h=h+s.b(torch.relu(s.a(torch.cat([h,q],-1)))); o.append(s.out(h))
        return o
net=Net(); opt=torch.optim.AdamW(net.parameters(),lr=1e-3,weight_decay=.1,betas=(.9,.98))
X,K=torch.meshgrid(torch.arange(P),torch.arange(1,P),indexing='ij'); X=X.flatten(); K=K.flatten(); lo=K<=8
x1=torch.arange(P); k0=torch.zeros(P,dtype=torch.long)
if practice:
    for i in range(5000):
        o=net(x1,k0,8); y=[ans(x1,torch.full_like(x1,j+1)) for j in range(8)]
        if i%100==0 and min((o[j].argmax(-1)==y[j]).float().mean().item() for j in range(8))>=.99: break
        opt.zero_grad(); (sum(ce(o[j],y[j]) for j in range(8))/8).backward(); opt.step()
for z in opt.param_groups: z['weight_decay']=1.
def see(m):
    with torch.no_grad():
        o=m(xt,kt,2)[-1]; r=m(xa,ka,2)[-1]; c=o.gather(1,yt[:,None])[:,0]; mg=(c-o.scatter(1,yt[:,None],-1e9).max(1).values).mean().item()
        return (o.argmax(-1)==yt).float().mean().item(),ce(o,yt).item(),mg,ce(r,ya).item(),sum(p.pow(2).sum().item() for p in m.parameters())**.5
def go(m,op,a,b,gen,stop):
    for i in range(a,b):
        if stop and i%50==0 and see(m)[0]>=.95: return i
        j=torch.randperm(n,generator=gen)[:n//2]; op.zero_grad(); ce(m(xa[j],ka[j],2)[-1],ya[j]).backward(); op.step()
    return None
if practice:
    with torch.no_grad(): o=net(x1,k0,8); low=min((o[j].argmax(-1)==ans(x1,torch.full_like(x1,j+1))).float().mean().item() for j in range(8)); PU=i
if keep: torch.save({'net':net.state_dict(),'cyc':cyc},f'{keep}/state{trunk}_p{practice}.pt')
s0=copy.deepcopy(net.state_dict()); o0=copy.deepcopy(opt.state_dict())
for sp in splits:
    # places run round the hidden circle; symbols are looked up afterwards
    hi=torch.where(~lo)[0]; hi=hi[torch.randperm(len(hi),generator=torch.Generator().manual_seed(77000+sp))]; Y=cyc[X]; tr,te=hi[:DIR],hi[DIR:]
    xa=torch.cat([Y[lo],Y[tr]]); ka=torch.cat([K[lo],K[tr]]); ya=ans(xa,ka); xt,kt=Y[te],K[te]; yt=ans(xt,kt); n=len(xa)
    m=Net(); m.load_state_dict(s0); op=torch.optim.AdamW(m.parameters(),lr=1e-3,betas=(.9,.98)); op.load_state_dict(copy.deepcopy(o0)); v=see(m); t0=time.time()
    t=go(m,op,0,CAP,torch.Generator().manual_seed(1000*trunk+7*sp+luck),True)
    print('CELL state %d split %d luck %d practice %d pupdates %d plow %.3f unseen0 %.3f heldloss0 %.3f margin0 %.3f trainloss0 %.3f norm0 %.2f | jump %s time %.0fs'%(trunk,sp,luck,practice,PU,low,*v,t if t is not None else 'none',time.time()-t0),flush=True)
