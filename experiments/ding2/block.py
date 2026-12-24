"""BLOCK: the building block is GIVEN at the start (causal version of READOUT).  Same training as METHOD1's left practice; only the starting symbol codes are projected on one block of A5 and scaled back to equal size; all weights stay free.
Then: accuracy, final state's blocks, new questions from few examples (whole state; answer scores; look-up on own answers), first join.
python3 block.py OUT BLOCK:SEED[:UPDATES] ...     BLOCK = 3, 4, 5 or free"""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from readout import *
def train_block(b,seed,cap=15000,B=1024,lr=.003,L=3):
    g=torch.Generator().manual_seed(5*10**6+seed); w,f,m=build('once',L,256,4,g); e=torch.arange(4*61).reshape(4,61)[:,:60]
    with torch.no_grad():
        if b!='free':
            for k in range(4): E=w[0][e[k]]; X=(PR[b].float()@E); w[0][e[k]]=X*E.norm()/X.norm()
    opt=torch.optim.AdamW(w,lr=lr,weight_decay=.1,betas=(.9,.98))
    for n in range(1,cap+1):
        q=torch.randint(N,(B,4),generator=g); y=prod(T,q,0,4); h=B//2; y[:h]=T[q[:h,0],q[:h,1]]; q[:h,2:]=N
        for z in opt.param_groups: z['lr']=lr*min(1,(cap-n+1)/(cap*.3))
        opt.zero_grad(); ce(f(q),y).backward(); opt.step()
    return [x.detach() for x in w]
if __name__=='__main__':
    o=open(sys.argv[1],'a'); F=lambda r:' '.join('%.2f'%v for v in r)
    for J in sys.argv[2:]:
        b,s,*c=J.split(':'); w=train_block(b,int(s),*map(int,c)); torch.save(w,'scratch/ding2/block_%s.pt'%J.replace(':','_')); g=torch.Generator().manual_seed(12); q=torch.randint(N,(24000,4),generator=g); ans=prod(T,q,0,4)
        with torch.no_grad(): h=states(w,q)[3]; O=linear(h,w[5]); pr=O.argmax(1)
        s_=shares(torch.stack([h[ans==c].mean(0) for c in range(N)])); print('start',b,'seed',s,'updates',(c or [15000])[0],'| right %.3f'%(pr==ans).float().mean(),'| blocks',' '.join('%s:%.2f'%z for z in s_.items()),*['| %s state %s ; scores %s ; lookup %s'%(t,F(curve(h,ans,lab,g)),F(curve(O,ans,lab,g)),F(lookup(pr,ans,lab,g))) for t,lab in TASK.items()],file=o,flush=True)
