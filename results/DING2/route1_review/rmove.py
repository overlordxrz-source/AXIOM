"""Reviewer's transfer runs: same training loop as route.move (copied), but the whole accuracy curve, any data seed, any checking distance, and probes on the finished network.
Probe: state after step i replaced by the mean over 60 question variants that keep the product of two places (word order); right answers afterwards.  left = first two places of the word, right = last two.  old = the pair the arm practised first (a,b or b,c).
python3 rmove.py OUT TASKS STEP DATASEEDS EVERY FILE[,FILE...]      FILE may be fresh:SEED"""
import sys,time; sys.path.insert(0,'experiments/ding2'); from route import *
def run(w0,task,lr,cap,seed,every,stop=.95):
    g=torch.Generator().manual_seed(seed); w=[x.detach().clone().requires_grad_() for x in w0]; w[5]=torch.zeros(N,64,requires_grad=True); opt=torch.optim.AdamW(w,lr=lr,weight_decay=.1,betas=(.9,.98)); q=torch.randint(N,(4000,4),generator=g); y=word(q,task); F=lambda q:linear(states(w,q)[3],w[5]); C=[]
    for n in range(1,cap+1):
        p=torch.randint(N,(1024,4),generator=g); opt.zero_grad(); ce(F(p),word(p,task)).backward(); opt.step()
        if n%every==0:
            with torch.no_grad(): a=(F(q).argmax(1)==y).float().mean().item()
            C.append((n,a))
            if a>=stop: break
    return C,[x.detach() for x in w],q,y
def pair(q,i,j):   # 60 variants of every question with the same product (place i)*(place j)
    n=len(q); v=torch.arange(N)[None].expand(n,N); x=q[:,None].repeat(1,N,1); x[:,:,i]=v; x[:,:,j]=T[inv[v],T[q[:,i],q[:,j]][:,None].expand(n,N)]; return x.reshape(-1,4)
def probe(w,q,y,i,j,k):
    with torch.no_grad(): m=states(w,pair(q,i,j))[k].view(len(q),N,-1).mean(1); return (go(w,m,3-k)==y).float().mean().item()
if __name__=='__main__':
    out,tasks,lr,seeds,every=sys.argv[1],sys.argv[2].split(','),float(sys.argv[3]),[int(x) for x in sys.argv[4].split(',')],int(sys.argv[5]); o=open(out,'a'); t0=time.time()
    for sd in seeds:
        for f in sys.argv[6].split(','):
            w0=start(int(f.split(':')[1]))[0] if f.startswith('fresh:') else torch.load(f); nm=f.split('/')[-1].replace('.pt','').replace('fresh:','r_fresh_')
            for t in tasks:
                C,w,q,y=run(w0,t,lr,3000,sd,every); at=lambda x:next((n for n,a in C if a>=x),None); P=['abcd'.index(c) for c in t]; z,yy=q[:200],y[:200]; s=''
                if len(P)==3:
                    for k in(1,2): s+=' | step %d left %.2f right %.2f ab %.2f bc %.2f'%(k,probe(w,z,yy,P[0],P[1],k),probe(w,z,yy,P[1],P[2],k),probe(w,z,yy,0,1,k),probe(w,z,yy,1,2,k))
                print(nm,'| task',t,'| step %g'%lr,'| dataseed',sd,'| at .5 .8 .9 .95:',at(.5),at(.8),at(.9),at(.95),'| end %.3f'%C[-1][1],s,'| %d s'%(time.time()-t0),file=o,flush=True)
