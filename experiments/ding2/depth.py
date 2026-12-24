"""DEPTH (24 December 2026): what do extra loops buy on chains of symbols whose order matters?   Task and training as in wait2.py (k symbols shown at once -> their product; A5 or circle; fresh random questions; step size falls to zero over the last 30%).
python3 depth.py OUT JOB JOB ...    JOB = world:seed:decay:step:ARM:L:W:updates[:K]      K = longest chain in training (default 4)
ARM  rec    the same layer L times, reads all symbols again each time (as in wait2.py)      ff    L different layers, reads again each time
     once   the same layer L times, symbols are read only once, before the first loop       onceff the same with L different layers
     mark   as rec, but ONE table for the symbols plus a learned mark for the place, multiplied in and added, places kept apart by the layer's input being their list
     sum    as rec, ONE table, symbols simply added up: cannot see order (control: must stay under the exact order-blind ceiling)
     sumpos as sum, but a learned mark for the place is added to each symbol before a small layer of its own, then added up: order must come through the marks
W = width.  Printed: share right per length; answers kept after shuffling a question's symbols; wrong answers that are the product in another order (and what chance would give); multiplications per question and in training."""
import sys,itertools,torch
sys.path.insert(0,'experiments/ding2')
from wait1 import table
from torch.nn.functional import cross_entropy as ce,embedding,linear
import os
torch.set_num_threads(1); N=60; H=int(os.environ.get('STATE','64'))   # size of the inner state (64 in all registered runs); only arms once/onceff may change it
def build(arm,L,W,K,g):
    r=lambda *s,z=1.:(torch.randn(*s,generator=g)*z).requires_grad_(); u=lambda n,k:((torch.rand(n,k,generator=g)*2-1)/k**.5).requires_grad_()
    one=arm in('mark','sum','sumpos'); E=64 if arm in('sum','sumpos') else 64*K; read=0 if arm[:4]=='once' else E; kinds=L if arm in('ff','onceff') else 1
    emb=r((1 if one else K)*(N+1),64); lay=[[u(W,H+read),r(W,z=.05),u(H,W),r(H,z=.03)] for _ in range(kinds)]; out=u(N,H); w=[emb]+[p for l in lay for p in l]+[out]; off=torch.zeros(K,dtype=torch.long) if one else torch.arange(K)*(N+1)
    if arm[:4]=='once': inn=u(H,E); w.append(inn)
    if arm=='mark': mk=r(K,64); w.append(mk)
    if arm=='sumpos': mk=r(K,64); s1=u(W,128); s2=u(64,W); w+=[mk,s1,s2]
    def f(q,states=False):
        e=embedding(q+off,emb)
        if arm=='mark': e=e*(1+mk)+mk
        if arm=='sumpos': e=linear(torch.relu(linear(torch.cat([e,mk.expand(len(q),K,64)],2),s1)),s2)
        e=e.sum(1) if arm in('sum','sumpos') else e.flatten(1); h=linear(e,inn) if arm[:4]=='once' else torch.zeros(len(q),H); S=[]
        for i in range(L):
            a,b,c,d=lay[i%kinds]; h=h+linear(torch.relu(linear(h if arm[:4]=='once' else torch.cat([h,e],1),a,b)),c,d); S.append(h)
        o=linear(h,out); return (o,S) if states else o
    m=L*(W*(H+read)+H*W)+H*N+(H*E if arm[:4]=='once' else 0)+(K*(128*W+W*64) if arm=='sumpos' else 0)
    return w,f,m
def asker(world,T,K,g):
    def ask(n,k):
        q=torch.randint(N,(n,K),generator=g); y=q[:,0]
        for i in range(1,k): y=T[y,q[:,i]]
        q=q.clone(); q[:,k:]=N; return q,y
    return ask
def train(world,seed,wd,lr,arm,L,W,cap,K=4,B=1024,each=0):
    g=torch.Generator().manual_seed(3*10**6+seed); T=table(world); ask=asker(world,T,K,g); w,f,m=build(arm,L,W,K,g); KS=range(2,K+1)
    opt=torch.optim.AdamW(w,lr=lr,weight_decay=wd,betas=(.9,.98)); curve=[]; g2=torch.Generator().manual_seed(77); ask2=asker(world,T,K,g2)
    for n in range(1,cap+1):
        p=[ask(B//len(KS),k) for k in KS]; q=torch.cat([a for a,_ in p]); y=torch.cat([b for _,b in p])
        for z in opt.param_groups: z['lr']=lr*min(1,(cap-n+1)/(cap*.3))
        opt.zero_grad(); ce(f(q),y).backward(); opt.step()
        if each and n%each==0:
            with torch.no_grad(): q,y=ask2(2000,K); curve.append(round((f(q).argmax(1)==y).float().mean().item(),2))
    return f,w,m,ask,T,curve
def order_use(f,T,K,g,n=1500):
    """on questions of full length: how often does the answer survive a shuffle; are wrong answers products of the same symbols in another order"""
    P=torch.tensor(list(itertools.permutations(range(K)))); q=torch.randint(N,(n,K),generator=g); r=q[:,P]; y=r[:,:,0]
    for i in range(1,K): y=T[y,r[:,:,i]]
    with torch.no_grad(): a=f(q).argmax(1); s=f(r[torch.arange(n),torch.randint(1,len(P),(n,),generator=g)]).argmax(1)
    hit=a==y[:,0]; bad=~hit; inn=(a[:,None]==y).any(1); chance=torch.tensor([(len(set(z.tolist()))-1)/59 for z in y])
    return (a==s).float().mean().item(),(inn&bad).sum().item()/max(1,bad.sum().item()),chance[bad].mean().item() if bad.any() else 0.
if __name__=='__main__':
    o=open(sys.argv[1],'a')
    for J in sys.argv[2:]:
        w,s,d,l,arm,L,W,c,*z=J.split(':'); K=int(z[0]) if z else 4; cap=int(c); f,_,m,ask,T,cu=train(w,int(s),float(d),float(l),arm,int(L),int(W),cap,K,each=cap//10); acc=[]
        with torch.no_grad():
            for k in range(2,K+1): q,y=ask(4000,k); acc.append((f(q).argmax(1)==y).float().mean().item())
        a,b,e=order_use(f,T,K,torch.Generator().manual_seed(5))
        print(w if H==64 else w+' state%d'%H,'| seed',s,'| decay',d,'| step',l,'| arm',arm,'| loops',L,'| width',W,'| updates',c,'| right',' '.join('%.3f'%x for x in acc),'| same after shuffle %.3f'%a,'| wrong but right for another order %.3f (chance %.3f)'%(b,e),'| mult per question %d, training %.1fe12'%(m,m*1024*cap*3/1e12),'| last length over time',*cu,file=o,flush=True)
