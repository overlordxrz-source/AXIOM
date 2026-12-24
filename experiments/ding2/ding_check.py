"""Is ding.cpp the same calculation as cross.py's network and torch's AdamW? 64 bits, 20 updates of practice (8 loops, all with targets) and 20 of the direct phase (2 loops); then a planted fault that must be noticed. python3 ding_check.py"""
import subprocess,sys,os,numpy as np,torch,torch.nn as nn; sys.path.insert(0,'experiments/ding2'); from many import fresh,questions,P,D,W
T='scratch/ding2'; subprocess.run(['clang++','-O2','-std=c++17','-DREAL=double','-DACCELERATE_NEW_LAPACK','experiments/ding2/ding.cpp','-framework','Accelerate','-o',f'{T}/ding64'],check=True)
class Net(nn.Module):
    def __init__(s):
        super().__init__(); s.x=nn.Embedding(P,D); s.k=nn.Embedding(P,D); s.a=nn.Linear(2*D,W); s.b=nn.Linear(W,D); s.out=nn.Linear(D,P,bias=False)
    def forward(s,x,k,loops):
        h=s.x(x); q=s.k(k); o=[]
        for _ in range(loops): h=h+s.b(torch.relu(s.a(torch.cat([h,q],-1)))); o.append(s.out(h))
        return o
flat=lambda n:np.concatenate([p.detach().numpy().ravel() for p in n.parameters()]); worst=0
for name,L,wd in (('practice',8,.1),('direct',2,1.)):
    w,cyc=fresh(207); torch.manual_seed(207); net=Net().double(); pos=torch.empty(P,dtype=torch.long); pos[cyc]=torch.arange(P); th=flat(net); assert np.array_equal(th.astype(np.float32),np.concatenate([w[n].numpy().ravel() for n in ('x','k','a','ab','b','bb','out')]))
    if L==8: x=torch.arange(P); k=torch.zeros(P,dtype=torch.long); y=[cyc[(pos[x]+j+1)%P] for j in range(8)]
    else: (x,k,z),_=questions(cyc,11,2000); x,k,z=x[:1236],k[:1236],z[:1236]; y=[torch.full_like(z,-1),z]
    f=f'{T}/check.bin'; open(f,'wb').write(np.array([len(x),L,int(wd*1000)],np.int32).tobytes()+th.tobytes()+b''.join(v.numpy().astype(np.int32).tobytes() for v in [x,k]+y))
    op=torch.optim.AdamW(net.parameters(),lr=1e-3,weight_decay=wd,betas=(.9,.98))
    for i in range(20): o=net(x,k,L); u=[j for j in range(L) if y[j][0]>=0]; op.zero_grad(); (sum(nn.functional.cross_entropy(o[j],y[j]) for j in u)/len(u)).backward(); op.step()
    run=lambda n:np.frombuffer(subprocess.run([f'{T}/ding64','--check',f,str(n)],stdout=subprocess.PIPE,check=True).stdout); a,b=run(20),run(21); e,bad=np.abs(a-flat(net)).max(),np.abs(b-flat(net)).max(); print(name,'largest difference of any of the %d weights after 20 updates %.1e (must be tiny); after one update too many %.1e (must be large)'%(len(a),e,bad)); assert len(a)==len(th) and e<1e-9<1e-4<bad
print('CHECK PASSED')
