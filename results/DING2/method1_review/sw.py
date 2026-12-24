# continue a trained network with other practice (own code). jobs FROM:seed:L:TO:updates   TO in left mid right only
import sys,time,torch
from own import *
for j in sys.argv[1:]:
    a,s,L,b,cap=j.split(':'); L=int(L); cap=int(cap); t=time.time(); g=torch.Generator().manual_seed(9*10**7+int(s))
    w=[x.clone().requires_grad_() for x in torch.load(OUT+'w_%s_%s_%d.pt'%(a,s,L))]; 
    opt=torch.optim.AdamW(w,lr=.003,weight_decay=.1,betas=(.9,.98)); s0=brief([x.detach() for x in w],L); print(j,'start',s0,flush=True)
    if float(s0.split()[1])<.95: print(j,'start not solved, skipped',flush=True); continue
    at={'left':0,'mid':1,'right':2,'only':None}[b]; tr=[]
    for n in range(1,cap+1):
        q=torch.randint(60,(1024,4),generator=g); y=pr(q,0,4)
        if at is not None: q,y=short(q,y,at,512)
        for z in opt.param_groups: z['lr']=.003*min(1,n/500,(cap-n+1)/(cap*.3))
        opt.zero_grad(); ce(end(w,run(w,q,L)[-1]),y).backward(); opt.step()
        if n in(100,500,1000,2000,4000,7000,10000) or n==cap: 
            with torch.no_grad(): tr.append('%d:%s'%(n,brief(w,L)))
    torch.save([x.detach() for x in w],OUT+'w_%s-%s_%s_%d.pt'%(a,b,s,L)); print(j,'%.0f s'%(time.time()-t),' || '.join(tr),flush=True)
