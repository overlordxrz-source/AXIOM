"""Reviewer: networks WITHOUT any order of practice: both pairs in every batch from the first update on (half abcd, quarter ab, quarter bc), start codes in block 3, otherwise route.train_route.  Which join comes first is then decided by the start, not by the order.
python3 train_same.py OUT DIR UPDATES SEED ..."""
import sys,time; sys.path.insert(0,'experiments/ding2'); from route import *
def train(seed,cap,B=1024,lr=.003):
    w,g=start(seed,'3'); opt=torch.optim.AdamW(w,lr=lr,weight_decay=.1,betas=(.9,.98)); h=B//2; r=torch.arange(h); at=r%2
    for n in range(1,cap+1):
        q=torch.randint(N,(B,4),generator=g); y=prod(T,q,0,4); y[:h]=T[q[r,at],q[r,at+1]]; e=torch.full((h,4),N); e[r,at]=q[r,at]; e[r,at+1]=q[r,at+1]; q[:h]=e
        for z in opt.param_groups: z['lr']=lr*min(1,(cap-n+1)/(cap*.3))
        opt.zero_grad(); ce(linear(states(w,q)[3],w[5]),y).backward(); opt.step()
    return [x.detach() for x in w]
if __name__=='__main__':
    o=open(sys.argv[1],'a'); d=sys.argv[2]; cap=int(sys.argv[3])
    for s in sys.argv[4:]: t0=time.time(); w=train(int(s),cap); torch.save(w,f'{d}/r_same_{s}.pt'); print('arm same seed',s,'updates',cap,'|',report(w),'| %d s'%(time.time()-t0),file=o,flush=True)
