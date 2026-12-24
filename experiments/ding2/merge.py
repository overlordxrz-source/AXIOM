"""MERGE (24 December 2026): same total work, different sequential depth, and lengths beyond training.
One small merge layer (two states in, one state out) is applied k-1 times to k symbols. seq: left to right, k-1 waiting steps. tree: neighbours in pairs, ceil(log2 k) waiting steps. Same layer size, same number of merges.
Trained on final answers only, lengths 2 to KMAX; tested up to 64.    python3 merge.py OUT world:seed:decay:step:ARM:updates[:KMAX] ...     ARM = seq | tree
(The order of merging is GIVEN here, not found by the network.)"""
import sys,torch
sys.path.insert(0,'experiments/ding2'); from wait1 import table
from torch.nn.functional import cross_entropy as ce,embedding,linear
torch.set_num_threads(1); N=60; W=256
def main(J):
    w,s,d,l,arm,c,*z=J.split(':'); K=int(z[0]) if z else 4; cap=int(c); g=torch.Generator().manual_seed(4*10**6+int(s)); T=table(w)
    r=lambda *s,z=1.:(torch.randn(*s,generator=g)*z).requires_grad_(); u=lambda n,k:((torch.rand(n,k,generator=g)*2-1)/k**.5).requires_grad_()
    p=[r(N,64),u(W,128),r(W,z=.05),u(64,W),r(64,z=.03),u(N,64)]; nm=lambda h:8*h/h.norm(dim=-1,keepdim=True)
    m=lambda a,b:nm(linear(torch.relu(linear(torch.cat([a,b],-1),p[1],p[2])),p[3],p[4]))
    def f(q):
        h=nm(embedding(q,p[0]))
        if arm=='seq':
            a=h[:,0]
            for i in range(1,q.shape[1]): a=m(a,h[:,i])
            return linear(a,p[5])
        while h.shape[1]>1:
            n=h.shape[1]//2*2; y=m(h[:,0:n:2],h[:,1:n:2]); h=torch.cat([y,h[:,n:]],1)
        return linear(h[:,0],p[5])
    def ask(n,k):
        q=torch.randint(N,(n,k),generator=g); y=q[:,0]
        for i in range(1,k): y=T[y,q[:,i]]
        return q,y
    opt=torch.optim.AdamW(p,lr=float(l),weight_decay=float(d),betas=(.9,.98)); KS=range(2,K+1)
    for n in range(1,cap+1):
        for x in opt.param_groups: x['lr']=float(l)*min(1,(cap-n+1)/(cap*.3))
        L=0
        for k in KS: q,y=ask(1024//len(KS),k); L=L+ce(f(q),y)
        opt.zero_grad(); (L/len(KS)).backward(); opt.step()
    with torch.no_grad(): a=[(k,(f(q).argmax(1)==y).float().mean().item()) for k in (2,3,4,5,8,16,32,64) for q,y in [ask(2000,k)]]
    return '%s | seed %s | decay %s | step %s | arm %s | trained to %d | updates %d | '%(w,s,d,l,arm,K,cap)+' '.join('%d:%.3f'%x for x in a)
if __name__=='__main__':
    for J in sys.argv[2:]: print(main(J),file=open(sys.argv[1],'a'),flush=True)
