"""Before the Ding II, pilot 2: in phase 1 every loop j names f^j (step), f^SIG[j] (scram) or f^(7j) (power) for all 59 symbols, without being told k: same number of facts, same loops, same weight; phase 1 runs until every loop is right on 99% (or PHASE1_UPDATES). A hidden rule f moves 59 opaque symbols round one cycle. Question: where is x after k moves?
Phase 1 (k<=8): 'step' shows every symbol on the way, one per loop; 'twin' gets the same 472 answers, unchained, in two loops, same number of updates and loops charged; 'none' skips it.
'scram' gets the same answers in the same eight loops, but in a fixed scrambled order, so that no single step repeated gives them; 'power' steps with f^7 instead of f (same circle, wrong step).
Phase 2: direct answers for some pairs with k>8, two loops only. Score: unseen pairs with k>8.
python3 pilot.py ARM SEED DIRECT PHASE1_UPDATES PHASE2_UPDATES [wd]"""
import sys,time,torch,torch.nn as nn
arm,seed,direct,u1,u2=sys.argv[1],*map(int,sys.argv[2:6]); wd=float(sys.argv[6]) if len(sys.argv)>6 else 1.0
torch.set_num_threads(1); g=torch.Generator().manual_seed(seed); torch.manual_seed(seed)
P=59; D=64; W=256
cyc=torch.randperm(P,generator=g); pos=torch.empty(P,dtype=torch.long); pos[cyc]=torch.arange(P)
def ans(x,k): return cyc[(pos[x]+k)%P]
class Net(nn.Module):
    def __init__(s):
        super().__init__(); s.x=nn.Embedding(P,D); s.k=nn.Embedding(P,D); s.a=nn.Linear(2*D,W); s.b=nn.Linear(W,D); s.out=nn.Linear(D,P,bias=False)
    def forward(s,x,k,loops):
        h=s.x(x); q=s.k(k); o=[]
        for _ in range(loops): h=h+s.b(torch.relu(s.a(torch.cat([h,q],-1)))); o.append(s.out(h))
        return o
SIG=list(range(1,9)) if arm!='scram' else [4,7,1,8,3,6,2,5]; MULT=7 if arm=='power' else 1
net=Net(); opt=torch.optim.AdamW(net.parameters(),lr=1e-3,weight_decay=wd,betas=(.9,.98)); ce=nn.CrossEntropyLoss()
X,K=torch.meshgrid(torch.arange(P),torch.arange(1,P),indexing='ij'); X=X.flatten(); K=K.flatten(); lo=K<=8
xs,ks=X[lo],K[lo]; x1=torch.arange(P); k0=torch.zeros(P,dtype=torch.long); wd1=float(sys.argv[7]) if len(sys.argv)>7 else wd; hi=torch.where(~lo)[0]; hi=hi[torch.randperm(len(hi),generator=g)]; tr,te=hi[:direct],hi[direct:]
t0=time.time()
for z in opt.param_groups: z['weight_decay']=wd1
if arm!='none':
    for i in range(u1):
        opt.zero_grad()
        if arm in('step','scram','power'):
            o=net(x1,k0,8); y=[ans(x1,torch.full_like(x1,SIG[j]*MULT%P)) for j in range(8)]; loss=sum(ce(o[j],y[j]) for j in range(8))/8
            if i%100==0:
                acc=[(o[j].argmax(-1)==y[j]).float().mean().item() for j in range(8)]
                if min(acc)>=.99: break
        else: loss=ce(net(xs,ks,2)[-1],ans(xs,ks))
        loss.backward(); opt.step()
    with torch.no_grad(): p1=(net(xs,ks,2)[-1].argmax(-1)==ans(xs,ks)).float().mean().item(); print(f'phase1 {arm} seed {seed} updates {i} worst loop {min(acc) if arm in ("step","scram","power") else -1:.3f} loss {loss.item():.4f} two-loop accuracy on k<=8 {p1:.3f} time {time.time()-t0:.1f}s')
for z in opt.param_groups: z['weight_decay']=wd

# inner measures at the end of practice; nothing here uses unseen answers. fourier = needs the hidden cycle, only a ceiling
with torch.no_grad():
    H=[net.x(x1)]; q=net.k(k0)
    for _ in range(8): h=H[-1]; H.append(h+net.b(torch.relu(net.a(torch.cat([h,q],-1)))))
    o=net(x1,k0,8); y=[ans(x1,torch.full_like(x1,SIG[j]*MULT%P)) for j in range(8)]
    lossv=sum(ce(o[j],y[j]).item() for j in range(8))/8
    marg=sum((o[j].gather(1,y[j][:,None])[:,0]-o[j].scatter(1,y[j][:,None],-1e9).max(1).values).mean().item() for j in range(8))/8
    norm=sum(p.pow(2).sum().item() for p in net.parameters())**.5
    r2=[]
    for j in range(8):
        A,B=H[j]-H[j].mean(0),H[j+1]-H[j+1].mean(0); num=den=0
        for f in range(6):
            te_=torch.arange(P)%6==f; At,Bt=A[~te_],B[~te_]; G=At.T@At; W_=torch.linalg.solve(G+0.1*G.diagonal().mean()*torch.eye(D),At.T@Bt); num+=((B[te_]-A[te_]@W_)**2).sum().item(); den+=(B[te_]**2).sum().item()
        r2.append(1-num/den)
    E=net.x.weight-net.x.weight.mean(0); sv=torch.linalg.svdvals(E)**2; pr=(sv.sum()**2/(sv**2).sum()).item(); top2=(sv[:2].sum()/sv.sum()).item()
    F=torch.fft.rfft(E[cyc],dim=0).abs().pow(2).sum(1)[1:]; four=(F.max()/F.sum()).item()
    K_=net.x.weight@net.out.weight.T
    print(f'PROBE {arm} {seed} loss {lossv:.4f} margin {marg:.3f} updates {i} norm {norm:.3f} linear {sum(r2)/8:.3f} dim {pr:.2f} top2 {top2:.3f} fourier {four:.3f}')
