"""ROUTE (question A of 25 December 2026): do two networks that solve a*b*c*d equally well, in the same inner form, from the same start and with the same practice in total, but with a different first join, move to new tasks at different speed?
Practice, three equal phases, half of every batch abcd: arm ab = short questions ab, then bc, then both; arm bc = bc, then ab, then both.  The symbols drawn are the same in both arms; only the order of practice differs.
python3 route.py train OUT WEIGHTDIR ARM:SEED[:PHASE[:BLOCK]] ...      python3 route.py move OUT WEIGHTFILE TASK STEP [CAP] ...(repeat with commas: TASK,TASK STEP,STEP)
Printed for a trained network: right; short ab, short bc; block shares of the final class means; first join after step 1, the other two symbols held fixed (avg = state replaced by the mean over 60 pairs with the same product; move = that mean exchanged for another product's).
New tasks, all weights free, new output layer from zero: dab = d*(ab), dbc = d*(bc), dac = d*(ac) (needs neither), abd = (ab)*d, bca = (bc)*a, acb = (ac)*b, also bda = (bd)*a and dbd-free variants by name: any word over abcd = product in that order."""
import sys,os,torch; sys.path.insert(0,'experiments/ding2'); from readout import *
from torch.nn.functional import cross_entropy as ce
torch.set_num_threads(1)
def word(q,s):
    y=q[:,'abcd'.index(s[0])]
    for c in s[1:]: y=T[y,q[:,'abcd'.index(c)]]
    return y
def start(seed,b='3'):
    g=torch.Generator().manual_seed(5*10**6+seed); w,f,m=build('once',3,256,4,g); e=torch.arange(4*61).reshape(4,61)[:,:60]
    with torch.no_grad():
        if b!='free':
            for k in range(4): E=w[0][e[k]]; X=(PR[b].float()@E); w[0][e[k]]=X*E.norm()/X.norm()
    return w,g
def train_route(arm,seed,phase=10000,b='3',B=1024,lr=.003):
    w,g=start(seed,b); opt=torch.optim.AdamW(w,lr=lr,weight_decay=.1,betas=(.9,.98)); cap=3*phase; h=B//2
    for n in range(1,cap+1):
        q=torch.randint(N,(B,4),generator=g); y=prod(T,q,0,4); p=(n-1)//phase; first=(arm=='ab')==(p==0); at=torch.full((h,),0 if first else 1) if p<2 else torch.arange(h)%2
        r=torch.arange(h); y[:h]=T[q[r,at],q[r,at+1]]; e=torch.full((h,4),N); e[r,at]=q[r,at]; e[r,at+1]=q[r,at+1]; q[:h]=e
        for z in opt.param_groups: z['lr']=lr*min(1,(cap-n+1)/(cap*.3))
        opt.zero_grad(); ce(linear(states(w,q)[3],w[5]),y).backward(); opt.step()
    return [x.detach() for x in w]
def go(w,h,i):
    a,b,c,d=w[1:5]
    for _ in range(i): h=h+linear(torch.relu(linear(h,a,b)),c,d)
    return linear(h,w[5]).argmax(1)
def joins(w,n=200,i=1):
    g=torch.Generator().manual_seed(4242); q=torch.randint(N,(n,4),generator=g); y=prod(T,q,0,4); r={}; S=lambda q:states(w,q)[i]; h=S(q)
    def fam(x,p): z=q[:,None].repeat(1,N,1); u=torch.arange(N)[None].expand(n,N); z[:,:,x]=u; z[:,:,x+1]=T[inv[u],p[:,None].expand(n,N)]; return z.reshape(-1,4)
    for k,x in(('ab',0),('bc',1),('cd',2)):
        p=T[q[:,x],q[:,x+1]]; new=(p+torch.randint(1,N,(n,),generator=g))%N; m0=S(fam(x,p)).view(n,N,-1).mean(1); m1=S(fam(x,new)).view(n,N,-1).mean(1); t=new
        if x: t=T[prod(T,q,0,x),t]
        if x<2: t=T[t,prod(T,q,x+2,4)]
        r[k]=((go(w,m0,3-i)==y).float().mean().item(),(go(w,h-m0+m1,3-i)==t).float().mean().item())
    return r
def report(w):
    g=torch.Generator().manual_seed(12); q=torch.randint(N,(12000,4),generator=g); ans=prod(T,q,0,4)
    with torch.no_grad():
        h=states(w,q)[3]; ok=(linear(h,w[5]).argmax(1)==ans).float().mean().item(); sh=shares(torch.stack([h[ans==c].mean(0) for c in range(N)])); s=[]
        for x in(0,1): e=torch.full((4000,4),N); e[:,x:x+2]=q[:4000,x:x+2]; s.append((linear(states(w,e)[3],w[5]).argmax(1)==T[e[:,x],e[:,x+1]]).float().mean().item())
        j=joins(w)
    return 'right %.3f | short ab %.2f bc %.2f | blocks %s | first join avg/move %s'%(ok,*s,' '.join('%s:%.2f'%z for z in sh.items()),' '.join('%s %.2f/%.2f'%(k,*v) for k,v in j.items()))
def move(w0,task,lr,cap=3000,seed=21,wd=.1):
    """updates of 1,024 fresh examples until .95 right on 4,000 fresh questions (checked every 10)"""
    g=torch.Generator().manual_seed(seed); w=[x.detach().clone().requires_grad_() for x in w0]; w[5]=torch.zeros(N,64,requires_grad=True); opt=torch.optim.AdamW(w,lr=lr,weight_decay=wd,betas=(.9,.98)); q=torch.randint(N,(4000,4),generator=g); y=word(q,task); F=lambda q:linear(states(w,q)[3],w[5]); a=0; half=None
    for n in range(1,cap+1):
        p=torch.randint(N,(1024,4),generator=g); opt.zero_grad(); ce(F(p),word(p,task)).backward(); opt.step()
        if n%10==0:
            with torch.no_grad(): a=(F(q).argmax(1)==y).float().mean().item()
            if half is None and a>=.5: half=n
            if a>=.95: break
    # beside: is the product the task needs already there after step 1 of the new solution?  (state after step 1 replaced by the mean over 60 pairs with the same product)
    with torch.no_grad():
        u='abc'.find(task[1]); f=float('nan')
        if task[2]=='abcd'[u+1]:
            z=q[:200]; v=torch.arange(N)[None].expand(200,N); x=z[:,None].repeat(1,N,1); x[:,:,u]=v; x[:,:,u+1]=T[inv[v],T[z[:,u],z[:,u+1]][:,None].expand(200,N)]; m=states(w,x.reshape(-1,4))[1].view(200,N,-1).mean(1); f=(go(w,m,2)==y[:200]).float().mean().item()
    return (n if a>=.95 else None),half,a,f
if __name__=='__main__':
    mode,out=sys.argv[1:3]; o=open(out,'a')
    if mode=='train':
        d=sys.argv[3]; os.makedirs(d,exist_ok=True)
        for J in sys.argv[4:]: arm,s,*z=J.split(':'); ph=int(z[0]) if z else 10000; b=z[1] if len(z)>1 else '3'; w=train_route(arm,int(s),ph,b); torch.save(w,f'{d}/r_{arm}_{s}.pt'); print('arm',arm,'seed',s,'phase',ph,'block',b,'|',report(w),file=o,flush=True)
    elif mode=='call':   # rival without any training: ask the network two of the short questions it already answers, one after the other
        for f in sys.argv[3].split(','):
            w=torch.load(f); g=torch.Generator().manual_seed(21); q=torch.randint(N,(4000,4),generator=g)
            def ask(u,v,x): e=torch.full((4000,4),N); e[:,x]=u; e[:,x+1]=v; return linear(states(w,e)[3],w[5]).argmax(1)
            with torch.no_grad():
                for t in ('dab','dbc','dac'):
                    i,j,k=('abcd'.index(c) for c in t); y=word(q,t); r=[(ask(q[:,i],ask(q[:,j],q[:,k],x),z)==y).float().mean().item() for x in (0,1) for z in (0,1)]; print(f.split('/')[-1].replace('.pt',''),'| task',t,'| own short answers called twice, right (places ab/ab, ab/bc, bc/ab, bc/bc)',' '.join('%.3f'%v for v in r),file=o,flush=True)
    else:
        fs,tasks,lrs=sys.argv[3].split(','),sys.argv[4].split(','),[float(x) for x in sys.argv[5].split(',')]; cap=int(sys.argv[6]) if len(sys.argv)>6 else 3000
        for f in fs:
            w=start(int(f.split(':')[1]))[0] if f.startswith('fresh:') else torch.load(f)
            for t in tasks:
                for lr in lrs: n,h,a,z=move(w,t,lr,cap); print(f.split('/')[-1].replace('.pt',''),'| task',t,'| step %g'%lr,'| .95 after',n,'| .5 after',h,'| end %.3f'%a,'| needed product after step 1 %.2f'%z,file=o,flush=True)
