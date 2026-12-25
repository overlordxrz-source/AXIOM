"""Reviewer: what differs between the two arms besides the first join?  Forward passes only.  python3 measure.py OUT FILE..."""
import sys; sys.path.insert(0,'experiments/ding2'); sys.path.insert(0,'results/DING2/route1_review'); from rmove import *; from carry import fit
def triple(w,q,y,x,k=2,m=240):   # state after step k replaced by the mean over m variants with the same product of three neighbouring places
    n=len(q); g=torch.Generator().manual_seed(77); u,v=torch.randint(N,(n,m),generator=g),torch.randint(N,(n,m),generator=g); z=q[:,None].repeat(1,m,1); p=prod(T,q,x,x+3)[:,None].expand(n,m); z[:,:,x]=u; z[:,:,x+1]=v; z[:,:,x+2]=T[inv[T[u,v]],p]
    with torch.no_grad(): h=states(w,z.reshape(-1,4))[k].view(n,m,-1).mean(1); return (go(w,h,3-k)==y).float().mean().item()
o=open(sys.argv[1],'a'); L={}
g=torch.Generator().manual_seed(33); Q,q=torch.randint(N,(40000,4),generator=g),torch.randint(N,(12000,4),generator=g); y=prod(T,q,0,4)
for f in sys.argv[2:]:
    w=torch.load(f); nm=f.split('/')[-1][:-3]; z,yy=q[:200],y[:200]
    with torch.no_grad():
        S=states(w,q); lo=linear(S[3],w[5]); loss=ce(lo,y).item(); top=lo.topk(2,1)[0]; E=w[0].reshape(4,61,64)[:,:60]; inn=w[6]
        code=[(E[k]-E[k].mean(0)).pow(2).sum(1).mean().sqrt().item() for k in range(4)]; cin=[((E[k]-E[k].mean(0))@inn[:,64*k:64*k+64].T).pow(2).sum(1).mean().sqrt().item() for k in range(4)]
        sh=lambda h,p:max(shares(torch.stack([h[p==c].mean(0) for c in range(N)])).items(),key=lambda v:v[1])
        ex=lambda h,p:(sum((p==c).sum()*((h[p==c].mean(0)-h.mean(0))**2).sum() for c in range(N))/((h-h.mean(0))**2).sum()).item()
        r=['loss %.5f'%loss,'margin %.1f'%(top[:,0]-top[:,1]).mean().item(),'norms code/step/in/out '+' '.join('%.1f'%w[i].norm().item() for i in(0,1,3,6,5)),'code size a b c d '+' '.join('%.2f'%v for v in code),'as fed in '+' '.join('%.2f'%v for v in cin),'state size '+' '.join('%.1f'%(h-h.mean(0)).pow(2).sum(1).mean().sqrt().item() for h in S)]
        for nn,k,p in(('1 ab',1,prod(T,q,0,2)),('1 bc',1,prod(T,q,1,3)),('2 abc',2,prod(T,q,0,3)),('2 bcd',2,prod(T,q,1,4)),('3 abcd',3,y)): b=sh(S[k],p); r.append('form %s %s:%.2f explains %.2f'%(nn,*b,ex(S[k],p)))
        r.append('used after step 2 (averaged): abc %.2f bcd %.2f | pairs ab %.2f bc %.2f cd %.2f'%(triple(w,z,yy,0),triple(w,z,yy,1),*(probe(w,z,yy,i,i+1,2) for i in range(3))))
        e=lambda x:(lambda e:(linear(states(w,e)[3],w[5]).argmax(1)==T[e[:,x],e[:,x+1]]).float().mean().item())(torch.cat([torch.where(torch.arange(4)[None].expand(4000,4).sub(x).clamp(-1,2).eq(0)|torch.arange(4)[None].expand(4000,4).eq(x+1),q[:4000],torch.tensor(N))],1)); r.append('short ab %.3f bc %.3f'%(e(0),e(1)))
        def ask(u,v,x): e=torch.full((4000,4),N); e[:,x]=u; e[:,x+1]=v; return linear(states(w,e)[3],w[5]).argmax(1)
        r.append('asked twice, worst place '+' '.join('%s %.3f'%(t,min((ask(q[:4000,i],ask(q[:4000,j],q[:4000,k],x),v)==word(q[:4000],t)).float().mean().item() for x in(0,1) for v in(0,1))) for t in('dab','dbc','dac') for i,j,k in[['abcd'.index(c) for c in t]]))
        L[nm]=(states(w,Q)[3],S[3],w)
    print(nm,'|',' | '.join(r),file=o,flush=True)
seeds=sorted({k.split('_')[2] for k in L})
def tr(a,b):
    M,c=fit(L[a][0],L[b][0])
    with torch.no_grad(): p=linear(L[a][1],M,c); h=L[b][1]; return (linear(p,L[b][2][5]).argmax(1)==y).float().mean().item(),1-((p-h)**2).sum().item()/((h-h.mean(0))**2).sum().item()
for i,s in enumerate(seeds):
    s2=seeds[(i+1)%len(seeds)]
    if 'r_ab_'+s in L and 'r_bc_'+s in L: print('linear translation of the final state, right / share of variance | seed',s,'| ab->bc same start %.2f %.2f'%tr('r_ab_'+s,'r_bc_'+s),'| bc->ab same start %.2f %.2f'%tr('r_bc_'+s,'r_ab_'+s),'| ab->ab other seed',s2,'%.2f %.2f'%tr('r_ab_'+s,'r_ab_'+s2),'| bc->bc other seed %.2f %.2f'%tr('r_bc_'+s,'r_bc_'+s2),'| ab->bc other seed %.2f %.2f'%tr('r_ab_'+s,'r_bc_'+s2),file=o,flush=True)
