"""WAIT2 (24 December 2026, exploratory): does a tuned looped network need more loops for longer chains?   Question: k symbols (2 to 4, all shown at once) -> their product.  World a5 (order matters) or circle (addition mod 60); same size, same network.
Fresh random chains in every update, tested on 4,000 new ones of each length (for 2 symbols all 3,600 pairs come up in training: no test of the unseen there).  Control `none`: the answer is drawn at random for each question.
Decision fixed beforehand: candidate kept if, each world at its own best setting, a5 needs more loops for 4 symbols than for 2 and the circle does not; otherwise dropped, and no third world is tried now.
python3 wait2.py OUT world:seed:decay:step:loops:updates[:width] ..."""
import sys,torch
sys.path.insert(0,'experiments/ding2')
from wait1 import table
from torch.nn.functional import cross_entropy as ce,embedding,linear
torch.set_num_threads(1); N=60; KS=(2,3,4)
def run(world,seed,wd,lr,L,cap,W=256,B=1024):
    g=torch.Generator().manual_seed(3*10**6+seed); T=table(world)
    def ask(n,k):
        q=torch.randint(N,(n,4),generator=g); y=q[:,0]
        for i in range(1,k): y=T[y,q[:,i]]
        q=q.clone(); q[:,k:]=N
        return q,(torch.randint(N,(n,),generator=g) if world=='none' else y)
    r=lambda *s,z=1.:(torch.randn(*s,generator=g)*z).requires_grad_(); u=lambda n,k:((torch.rand(n,k,generator=g)*2-1)/k**.5).requires_grad_()
    w=[r(4*(N+1),64),u(W,64*5),r(W,z=.05),u(64,W),r(64,z=.03),u(N,64)]; off=torch.arange(4)*(N+1)
    def f(q):
        e=embedding(q+off,w[0]).flatten(1); h=torch.zeros(len(q),64)
        for _ in range(L): h=h+linear(torch.relu(linear(torch.cat([h,e],1),w[1],w[2])),w[3],w[4])
        return linear(h,w[5])
    opt=torch.optim.AdamW(w,lr=lr,weight_decay=wd,betas=(.9,.98))
    for n in range(1,cap+1):
        p=[ask(B//3,k) for k in KS]; q=torch.cat([a for a,_ in p]); y=torch.cat([b for _,b in p])
        for z in opt.param_groups: z['lr']=lr*min(1,(cap-n+1)/(cap*.3))
        opt.zero_grad(); ce(f(q),y).backward(); opt.step()
    with torch.no_grad(): return [(f(q).argmax(1)==y).float().mean().item() for q,y in (ask(4000,k) for k in KS)]
if __name__=='__main__':
    o=open(sys.argv[1],'a')
    for J in sys.argv[2:]:
        w,s,d,l,L,c,*z=J.split(':'); W=int(z[0]) if z else 256; a=run(w,int(s),float(d),float(l),int(L),int(c),W); print(w,'| width',W,'| seed',s,'| decay',d,'| step',l,'| loops',L,'| updates',c,'| right for 2, 3, 4 symbols: %.3f %.3f %.3f'%tuple(a),file=o,flush=True)
