from swapx import *
import hist_copy as hc, statistics as st
def onehot(cyc,mu):  # exact solution of the practice with unordered states
    n=Net()
    with torch.no_grad():
        for q in n.parameters(): q.zero_()
        for u in range(P):
            v=(u+1)%P; n.x.weight[cyc[mu*u%P],u]=1; n.a.weight[u,u]=1; n.b.weight[v,u]=1; n.b.weight[u,u]-=1; n.out.weight[cyc[mu*u%P],u]=1
    return dict(n=n,cyc=cyc,mu=mu,seed=0)
O=[]
for s,mu in ((1,1),(2,7),(3,11),(4,1)):
    cyc=torch.randperm(P,generator=torch.Generator().manual_seed(s)); z=onehot(cyc,mu); o,_=z['n'].go(z['n'].x(cyc),8); j=torch.arange(P)
    print('one-hot network solves practice:',min((a.argmax(-1)==cyc[(j+mu*i)%P]).float().mean().item() for i,a in enumerate(o,1))); O.append(z)
print('swap between one-hot networks at the forecast renaming %.3f'%mean(score(nat(a),b) for a in O for b in O if a is not b),'one-hot donor into trained %.3f'%mean(score(nat(a),b) for a in O for b in R))
def cost(seed,lr,wd):
    cyc=torch.randperm(P,generator=torch.Generator().manual_seed(seed)); torch.manual_seed(seed); return hc.learn, Net(), cyc
from tr import run
r=[]
for s in range(305,325):
    cyc=torch.randperm(P,generator=torch.Generator().manual_seed(s)); torch.manual_seed(s); r.append(run(Net().state_dict(),None,cyc,1,.01,0,1,1500))
print('practice at .01, no decay, checked every 10: median',st.median(r),min(r),max(r))
