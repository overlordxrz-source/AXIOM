# from a fresh start with the repo's builder; practice half split over two places, or with changed share.  jobs PLACES:seed:L   e.g. ab+bc:611:3
import os,sys,time
from own import *
os.chdir('/Users/overlord/Projects/AXIOM'); sys.path.insert(0,'experiments/ding2')
from depth import build
for j in sys.argv[1:]:
    pl,s,L=j.split(':'); L=int(L); at=[{'ab':0,'bc':1,'cd':2}[x] for x in pl.split('+')]; t=time.time(); g=torch.Generator().manual_seed(3*10**6+int(s)); w,_,_=build('once',L,256,4,g); opt=torch.optim.AdamW(w,lr=.003,weight_decay=.1,betas=(.9,.98)); cap=30000
    for n in range(1,cap+1):
        q=torch.randint(60,(1024,4),generator=g); y=pr(q,0,4); h=512//len(at)
        Q=[q[512:]]; Y=[y[512:]]
        for i,x in enumerate(at): a,b=short(q[i*h:(i+1)*h],y[i*h:(i+1)*h],x,h); Q.append(a); Y.append(b)
        q,y=torch.cat(Q),torch.cat(Y)
        for z in opt.param_groups: z['lr']=.003*min(1,(cap-n+1)/(cap*.3))
        opt.zero_grad(); ce(end(w,run(w,q,L)[-1]),y).backward(); opt.step()
    w=[x.detach() for x in w]; torch.save(w,OUT+'w_%s_%s_%d.pt'%(pl,s,L)); print(j,'%.0f s'%(time.time()-t),brief(w,L),flush=True)
