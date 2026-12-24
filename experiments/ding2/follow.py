"""FOLLOW (exploratory): replay a CROSS1 cell and write down, every EVERY updates, what is inside. python3 follow.py STATE SPLIT LUCK PRACTICE OUT.npz [EVERY] [AFTER]
Same program as cross.py (checked: same update of the jump). Needs the saved starting state. Everything that uses the hidden circle ("ceiling" measures) is marked C; an outsider could not compute it.
Kept per look: acc/loss/margin on unseen, loss on training, weight size; C profile m(d) = mean score of the symbol d places after the right one (unseen and all pairs), C spread of the rest; C power of the 29 circle frequencies in x- and out-table;
power of the 29 frequencies in the k-table along k = 1..58 (public: k is a number); effective dimensions; share of distinct answers per k (public, needs no answers); C how many places off every answer is (pairs in the order place x 58 + k-1)."""
import sys,time,copy,numpy as np,torch,torch.nn as nn
trunk,sp,luck,practice=map(int,sys.argv[1:5]); OUT=sys.argv[5]; EVERY=int(sys.argv[6]) if len(sys.argv)>6 else 50; AFTER=int(sys.argv[7]) if len(sys.argv)>7 else 500
DIR=2000; CAP=8000; torch.set_num_threads(1); P=59; D=64; W=256; ce=nn.CrossEntropyLoss()
st=torch.load(f'scratch/ding2/states/state{trunk}_p{practice}.pt'); cyc=st['cyc']; pos=torch.empty(P,dtype=torch.long); pos[cyc]=torch.arange(P)
def ans(x,k): return cyc[(pos[x]+k)%P]
class Net(nn.Module):
    def __init__(s):
        super().__init__(); s.x=nn.Embedding(P,D); s.k=nn.Embedding(P,D); s.a=nn.Linear(2*D,W); s.b=nn.Linear(W,D); s.out=nn.Linear(D,P,bias=False)
    def forward(s,x,k,loops):
        h=s.x(x); q=s.k(k); o=[]
        for _ in range(loops): h=h+s.b(torch.relu(s.a(torch.cat([h,q],-1)))); o.append(s.out(h))
        return o
FR=torch.arange(1,30).float()*2*torch.pi/P; k58=torch.arange(1,P).float(); p59=torch.arange(P).float()
def basis(t): B=torch.stack([torch.cos(FR[:,None]*t),torch.sin(FR[:,None]*t)],1); return B/B.norm(dim=-1,keepdim=True)   # 29 x 2 x len
BX,BK=basis(p59),basis(k58)
X,K=torch.meshgrid(torch.arange(P),torch.arange(1,P),indexing='ij'); X=X.flatten(); K=K.flatten(); lo=K<=8
hi=torch.where(~lo)[0]; hi=hi[torch.randperm(len(hi),generator=torch.Generator().manual_seed(77000+sp))]; Y=cyc[X]; tr,te=hi[:DIR],hi[DIR:]
xa=torch.cat([Y[lo],Y[tr]]); ka=torch.cat([K[lo],K[tr]]); ya=ans(xa,ka); xt,kt=Y[te],K[te]; yt=ans(xt,kt); n=len(xa)
off=(pos[ans(Y,K)][:,None]+torch.arange(P))%P; sym=cyc[off]   # for pair i, symbol d places after the right one
def pr(M): s=torch.linalg.svdvals(M-M.mean(0))**2; return (s.sum()**2/(s**2).sum()).item()
def look(m):
    with torch.no_grad():
        L=m(Y,K,2)[-1]; A=L.gather(1,sym); A=A-A.mean(1,keepdim=True); mall=A.mean(0); ma=A[te].mean(0); s_all=(A-mall).std().item(); s_te=(A[te]-ma).std().item()
        o,r=L[te],m(xa,ka,2)[-1]; c=o.gather(1,yt[:,None])[:,0]; mg=(c-o.scatter(1,yt[:,None],-1e9).max(1).values)
        ex=(BX@m.x.weight[cyc]).pow(2).sum((1,2)); eo=(BX@m.out.weight[cyc]).pow(2).sum((1,2)); ek=(BK@(m.k.weight[1:])).pow(2).sum((1,2))
        G=L.argmax(-1).view(P,P-1); dist=np.mean([len(set(G[:,j].tolist())) for j in range(8,P-1)])/P
        v=[(o.argmax(-1)==yt).float().mean().item(),ce(o,yt).item(),mg.mean().item(),ce(r,ya).item(),sum(p.pow(2).sum().item() for p in m.parameters())**.5,s_all,s_te,pr(m.x.weight),pr(m.k.weight[1:]),pr(m.out.weight),dist,(r.argmax(-1)==ya).float().mean().item(),m.x.weight.norm().item(),m.k.weight[1:].norm().item(),m.out.weight.norm().item(),m.a.weight.norm().item(),m.b.weight.norm().item()]
        return v,mall.numpy(),ma.numpy(),ex.numpy(),ek.numpy(),eo.numpy(),A.argmax(1).numpy().astype(np.int8)
NAMES=['acc','loss','margin','trainloss','norm','noise_all','noise_unseen','dimx','dimk','dimout','distinct','trainacc','nx','nk','nout','na','nb']
m=Net(); m.load_state_dict(st['net']); op=torch.optim.AdamW(m.parameters(),lr=1e-3,weight_decay=1.,betas=(.9,.98))
if practice:   # cross.py carries the optimiser's memory over from practice; it was not saved, so practice is replayed
    torch.manual_seed(trunk); g=torch.Generator().manual_seed(trunk); torch.randperm(P,generator=g); m=Net(); op=torch.optim.AdamW(m.parameters(),lr=1e-3,weight_decay=.1,betas=(.9,.98)); x1=torch.arange(P); k0=torch.zeros(P,dtype=torch.long)
    for i in range(5000):
        o=m(x1,k0,8); y=[ans(x1,torch.full_like(x1,j+1)) for j in range(8)]
        if i%100==0 and min((o[j].argmax(-1)==y[j]).float().mean().item() for j in range(8))>=.99: break
        op.zero_grad(); (sum(ce(o[j],y[j]) for j in range(8))/8).backward(); op.step()
    assert all(torch.equal(a,b) for a,b in zip(m.state_dict().values(),st['net'].values())),'replayed practice differs from the saved state'
    for z in op.param_groups: z['weight_decay']=1.
gen=torch.Generator().manual_seed(1000*trunk+7*sp+luck); R=[]; T=[]; jump=None; i=0
while i<CAP:
    if i%50==0 and (jump is None or i%EVERY==0) or i%EVERY==0:
        v=look(m)
        if i%50==0 and jump is None and v[0][0]>=.95: jump=i
        if i%EVERY==0: R.append(v); T.append(i)
        if jump is not None and i>=jump+AFTER: break
    j=torch.randperm(n,generator=gen)[:n//2]; op.zero_grad(); ce(m(xa[j],ka[j],2)[-1],ya[j]).backward(); op.step(); i+=1
np.savez(OUT,t=np.array(T),v=np.array([r[0] for r in R]),names=NAMES,mall=np.array([r[1] for r in R]),mun=np.array([r[2] for r in R]),ex=np.array([r[3] for r in R]),ek=np.array([r[4] for r in R]),eo=np.array([r[5] for r in R]),miss=np.array([r[6] for r in R]),unseen=te.numpy(),jump=-1 if jump is None else jump)
print('FOLLOW state',trunk,'split',sp,'luck',luck,'practice',practice,'jump',jump,flush=True)
