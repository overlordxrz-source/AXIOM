# exploratory: is the right answer already inside a stuck network? blind repairs of the read-out table (no answers used)
import sys,torch,numpy as np; sys.path.insert(0,'experiments/ding2'); from many import *
torch.set_num_threads(1)
def run(seed,times,sp=11,luck=0,practice=1):
    st=torch.load(f'scratch/ding2/states/state{seed}_p{practice}.pt'); cyc=st['cyc']; w0,c0=fresh(seed); assert torch.equal(cyc,c0)
    w=stack([w0],'cpu'); ad=Adam(w); x1=torch.arange(P)[None]; k0=torch.zeros(1,P,dtype=torch.long); pos=torch.empty(P,dtype=torch.long); pos[cyc]=torch.arange(P); y=torch.stack([cyc[(pos[x1[0]]+j+1)%P] for j in range(8)])[:,None]
    if practice:
        for i in range(5000):
            if i%100==0:
                with torch.no_grad(): o=forward(w,x1,k0,8,True)
                if min((o[j].argmax(-1)==y[j]).float().mean().item() for j in range(8))>=.99: break
            l,g=grads(w,lambda w:sum(ce(q,y[j]) for j,q in enumerate(forward(w,x1,k0,8,True)))/8); ad.step(w,g,.1)
    tr,te=questions(cyc,sp,2000); gen=torch.Generator().manual_seed(1000*seed+7*sp+luck); n=len(tr[0]); H=None
    def score(w,out):
        with torch.no_grad(): v=dict(w); v['out']=out; o=forward(v,te[0][None],te[1][None],2)[0]; d=(pos[o.argmax(-1)]-pos[te[2]])%P; return (d==0).float().mean().item(),((d==0)|(d==1)|(d==P-1)).float().mean().item()
    for i in range(max(times)+1):
        if i in times:
            U=w['out']; nr=U.norm(dim=-1,keepdim=True); C=U-U.mean(1,keepdim=True); r=torch.randperm(P)
            u,s,vt=torch.linalg.svd(C[0],full_matrices=False); plane=(C[0]@vt[:2].T@vt[:2])[None]; four=(C[0]@vt[:4].T@vt[:4])[None]; eq=lambda M:M/M.norm(dim=-1,keepdim=True)
            a,b=score(w,U); print('net %d update %5d: as it is %.2f (within one step %.2f) | rows made equally long %.2f | centred and equal %.2f | best plane, equal %.2f | best 4 directions, equal %.2f | lengths shuffled %.2f | spread of lengths %.2f'%(seed,i,a,b,score(w,eq(U))[0],score(w,eq(C))[0],score(w,eq(plane))[0],score(w,eq(four))[0],score(w,eq(U)*nr[:,r])[0],(nr.std()/nr.mean()).item()),flush=True)
        j=torch.randperm(n,generator=gen)[:n//2][None]; l,g=grads(w,lambda w:ce(forward(w,tr[0][j],tr[1][j],2),tr[2][j])); ad.step(w,g,1.)
run(int(sys.argv[1]),[0,150,200,250,300,350,400,500,750,1000,1500,2000,2500][:int(sys.argv[2])])
