"""Independent small check (24 December 2026): direct questions only, no practice. (place on a hidden circle of 59, number of steps 1..58) -> symbol; two loops.
Own code, nothing imported from the other programs. Set-up: 472 short questions (steps up to 8) and 2,000 long ones are seen, 950 long ones never.  python3 tuned_check.py FIRST LAST"""
import sys,torch,statistics as S
from math import log
from torch.nn.functional import cross_entropy as ce,embedding,linear
torch.set_num_threads(1); P=59
def run(seed,wd,lr,junk=False,cap=2000):
    g=torch.Generator().manual_seed(10**6+seed); circle=torch.randperm(P,generator=g); q=[(i,k) for i in range(P) for k in range(1,P)]
    short=[z for z in q if z[1]<=8]; long=[z for z in q if z[1]>8]; o=torch.randperm(len(long),generator=g).tolist(); seen=short+[long[i] for i in o[:2000]]; un=[long[i] for i in o[2000:]]
    T=lambda L:(circle[torch.tensor([i for i,_ in L])],torch.tensor([k for _,k in L]),circle[torch.tensor([(i+k)%P for i,k in L])])
    (a,b,c),(ua,ub,uc)=T(seen),T(un)
    if junk: c=c[torch.randperm(len(c),generator=g)]
    r=lambda *s,z=1.:(torch.randn(*s,generator=g)*z).requires_grad_(); u=lambda n,m:((torch.rand(n,m,generator=g)*2-1)/m**.5).requires_grad_()
    w=[r(P,64),r(P,64),u(256,128),r(256,z=.05),u(64,256),r(64,z=.03),u(P,64)]
    def f(x,k):
        h=embedding(x,w[0]); e=embedding(k,w[1])
        for _ in range(2): h=h+linear(torch.relu(linear(torch.cat([h,e],1),w[2],w[3])),w[4],w[5])
        return linear(h,w[6])
    opt=torch.optim.AdamW(w,lr=lr,weight_decay=wd,betas=(.9,.98)); s95=u95=None
    for n in range(1,cap+1):
        j=torch.randperm(len(a),generator=g)[:len(a)//2]; opt.zero_grad(); ce(f(a[j],b[j]),c[j]).backward(); opt.step()
        if n%10==0:
            with torch.no_grad(): sa=(f(a,b).argmax(1)==c).float().mean().item(); ac=(f(ua,ub).argmax(1)==uc).float().mean().item()
            if s95 is None and sa>=.95: s95=n
            if ac>=.95: u95=n; break
    return s95,u95,ac
for s in range(int(sys.argv[1]),int(sys.argv[2])+1):
    for nm,wd,lr,junk in (('decay 4, step .001',4,.001,0),('decay 6, step .001',6,.001,0),('decay 2, step .02',2,.02,0),('decay 2, step .02, scrambled answers',2,.02,1)):
        a,b,c=run(s,wd,lr,junk,300 if junk else 2000); print('start',s,'|',nm,'| seen 95% at',a,'| unseen 95% at',b,'| unseen at the end %.3f'%c,flush=True)
