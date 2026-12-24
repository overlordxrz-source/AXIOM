# translators between networks with different blocks.  trans.py OUT DONOR RECEIVER
import sys,time,torch; sys.path.insert(0,'experiments/ding2'); from carry import *
D0='/private/tmp/claude-501/s/578582102183/scratchpad/review_block/'; o=open(sys.argv[1],'a'); ld=lambda f:net(f) if f[:3]=='raw' else torch.load(D0+f)
w,r=ld(sys.argv[2]),ld(sys.argv[3]); g=torch.Generator().manual_seed(9); Q,q=torch.randint(N,(60000,4),generator=g),torch.randint(N,(8000,4),generator=g); y=prod(T,q,0,4)
with torch.no_grad(): X,Y,x=states(w,Q),states(r,Q),states(w,q); right=(linear(x[3],w[5]).argmax(1)==y).float().mean().item()
print('== donor',sys.argv[2],'right %.3f'%right,'| receiver',sys.argv[3],file=o,flush=True)
with torch.no_grad():
    YQ=prod(T,Q,0,4); M=torch.stack([Y[3][YQ==c].mean(0) for c in range(N)]); print('   table of 60 after step 3 (donor answer -> receiver mean state -> receiver output): %.3f'%(linear(M[linear(x[3],w[5]).argmax(1)],r[5]).argmax(1)==y).float().mean(),file=o)
    for i in range(4):
        a,b=X[i]-X[i].mean(0),Y[i]-Y[i].mean(0); C=a.T@a/len(a); B=torch.linalg.solve(C+1e-4*C.diagonal().mean()*torch.eye(64),a.T@b/len(a)); a2=x[i]-X[i].mean(0); b2=states(r,q)[i]-Y[i].mean(0); print('   after step %d: share of receiver state a linear map predicts %.3f | answer right %.3f'%(i,1-((b2-a2@B)**2).sum()/(b2**2).sum(),(linear(go(r,a2@B+Y[i].mean(0),i),r[5]).argmax(1)==y).float().mean()),file=o,flush=True)
for i in (2,3):
    for kind in(('affine','curved') if i==2 else ('affine',)):
        g2=torch.Generator().manual_seed(5); mu,sd=X[i].mean(0),X[i].std(); ym,ys=Y[i].mean(0),Y[i].std()
        P=[torch.zeros(64,64),torch.zeros(64)]+([torch.randn(512,64,generator=g2)/8,torch.zeros(512),torch.randn(64,512,generator=g2)*.003] if kind=='curved' else []); P[0]=torch.randn(64,64,generator=g2)/8; P=[p.requires_grad_() for p in P]
        def tr(s): s=(s-mu)/sd; z=linear(s,P[0],P[1]); z=z+linear(torch.relu(linear(s,P[2],P[3])),P[4]) if len(P)>2 else z; return z*ys+ym
        opt=torch.optim.Adam(P,lr=.003); cap=4000
        for n in range(cap):
            for z in opt.param_groups: z['lr']=.003*(1-n/cap)
            p=torch.randint(N,(1024,4),generator=g)
            with torch.no_grad(): s=states(w,p)[i]
            L=ce(linear(go(r,tr(s),i),r[5]),prod(T,p,0,4)); opt.zero_grad(); L.backward(); opt.step()
        with torch.no_grad(): print('   after step %d %s translator trained on the answers: right %.3f'%(i,kind,(linear(go(r,tr(x[i]),i),r[5]).argmax(1)==y).float().mean()),file=o,flush=True)
