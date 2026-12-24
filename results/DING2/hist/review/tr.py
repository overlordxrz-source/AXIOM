import sys,time,json,statistics as st
from hist_copy import *
# one training run on 'chain with steps of mu2'; start = state dict, mem = optimiser state or None
def run(sd,mem,cyc,mu2,lr,wd,sc,cap):
    n=Net(); n.load_state_dict(sd)
    if sc!=1:
        with torch.no_grad():
            for q in n.parameters(): q.mul_(sc)
    opt=torch.optim.AdamW(n.parameters(),lr=lr,weight_decay=wd,betas=(.9,.98))
    if mem is not None:
        opt.load_state_dict(mem)
        for g in opt.param_groups: g['lr']=lr; g['weight_decay']=wd
    j=torch.arange(P); y=[cyc[(j+mu2*i)%P] for i in range(1,9)]
    for t in range(cap+1):
        o,_=n.go(n.x(cyc),8)
        if t%10==0 and min((a.argmax(-1)==b).float().mean().item() for a,b in zip(o,y))>=.99: return t
        opt.zero_grad(); (sum(ce(a,b) for a,b in zip(o,y))/8).backward(); opt.step()
    return cap+1
def prac(seed,lr=1e-3,wd=.1,mu=1,cap=5000):
    import copy
    cyc=torch.randperm(P,generator=torch.Generator().manual_seed(seed)); torch.manual_seed(seed); n=Net(); raw=copy.deepcopy(n.state_dict()); j=torch.arange(P); y=[cyc[(j+mu*i)%P] for i in range(1,9)]
    opt=torch.optim.AdamW(n.parameters(),lr=lr,weight_decay=wd,betas=(.9,.98)); t=0
    while True:
        o,_=n.go(n.x(cyc),8)
        if t%100==0 and min((a.argmax(-1)==b).float().mean().item() for a,b in zip(o,y))>=.99 or t==cap: break
        opt.zero_grad(); (sum(ce(a,b) for a,b in zip(o,y))/8).backward(); opt.step(); t+=1
    import copy as c
    return raw,c.deepcopy(n.state_dict()),c.deepcopy(opt.state_dict()),cyc,t
if __name__=='__main__':
    arm=sys.argv[1]; t0=time.time(); X=[prac(s) for s in range(301,305)]; cap=800
    chk=learn(practise(301,1)['n'],X[0][3],2,1e-3); print('control: same as learn()',chk,run(X[0][1],None,X[0][3],2,1e-3,.1,1,3000))
    out=[]
    for lr in (.001,.003,.01,.03):
        for wd in (.1,1,4):
            for sc in ((1,) if arm=='kept' else (1,.3,.1)):
                r=[run(x[0] if arm=='scratch' else x[1], x[2] if arm=='kept' else None, x[3],2,lr,wd,sc,cap) for x in X]; out.append((st.median(r),lr,wd,sc,r))
    out.sort(); print(arm,'cap',cap,'sec %.0f'%(time.time()-t0))
    for o in out[:7]: print(o)
    print('scale 1 best',next(o for o in out if o[3]==1))
