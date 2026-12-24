"""Why does the one-loop network with place marks (P1 of DEPTH1) keep half its answers after a shuffle?  Few different answers, or order ignored?"""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from depth import *
for name,job in (('P1',('a5',101,.1,.001,'sumpos',1,256,15000)),('R1',('a5',101,.1,.003,'rec',1,256,15000))):
    f,w,m,ask,T,c=train(*job); g=torch.Generator().manual_seed(5)
    for k in (3,4):
        q=torch.randint(N,(4000,4),generator=g); q[:,k:]=N; s=q.clone(); p=torch.stack([torch.randperm(k,generator=g) for _ in range(4000)]); s[:,:k]=q[:,:k].gather(1,p); mv=(s!=q).any(1); y=q[:,0]
        for i in range(1,k): y=T[y,q[:,i]]
        with torch.no_grad(): a,b=f(q).argmax(1),f(s).argmax(1)
        n=torch.bincount(a,minlength=60).float()/4000
        print(name,'symbols',k,'right %.3f'%(a==y).float().mean(),'| kept after a real change of order %.3f'%(a==b)[mv].float().mean(),'| would be kept if answers ignored the question %.3f'%(n**2).sum(),'| different answers used',int((n>0).sum()),'| commonest %.3f'%n.max(),flush=True)
