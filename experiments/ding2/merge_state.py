"""Networks with a KNOWN order of joining (layer and training as in merge.py, 4,000 updates, lengths 2 to 4), taken apart into steps for joins.py.  State = everything still alive, laid side by side."""
import torch
from wait1 import table
from torch.nn.functional import cross_entropy as ce,embedding,linear
N=60; W=256
def parts(arm,s):
    g=torch.Generator().manual_seed(4*10**6+s); T=table('a5'); r=lambda *s,z=1.:(torch.randn(*s,generator=g)*z).requires_grad_(); u=lambda n,k:((torch.rand(n,k,generator=g)*2-1)/k**.5).requires_grad_()
    p=[r(N,64),u(W,128),r(W,z=.05),u(64,W),r(64,z=.03),u(N,64)]; nm=lambda h:8*h/h.norm(dim=-1,keepdim=True); m=lambda a,b:nm(linear(torch.relu(linear(torch.cat([a,b],-1),p[1],p[2])),p[3],p[4]))
    first=lambda h:torch.cat([m(h[:,:64],h[:,64:128]),h[:,128:]],1); pair=lambda h:torch.cat([m(h[:,i:i+64],h[:,i+64:i+128]) if i+128<=h.shape[1] else h[:,i:i+64] for i in range(0,h.shape[1],128)],1); step=first if arm=='seq' else pair
    emb=lambda q:nm(embedding(q,p[0])).flatten(1); opt=torch.optim.AdamW(p,lr=.003,weight_decay=.1,betas=(.9,.98)); cap=4000
    for n in range(1,cap+1):
        for x in opt.param_groups: x['lr']=.003*min(1,(cap-n+1)/(cap*.3))
        L=0
        for k in (2,3,4):
            q=torch.randint(N,(341,k),generator=g); y=q[:,0]
            for i in range(1,k): y=T[y,q[:,i]]
            h=emb(q)
            while h.shape[1]>64: h=step(h)
            L=L+ce(linear(h,p[5]),y)
        opt.zero_grad(); (L/3).backward(); opt.step()
    return T,lambda q:[emb(q)],[step]*(3 if arm=='seq' else 2),lambda h:linear(h,p[5])
