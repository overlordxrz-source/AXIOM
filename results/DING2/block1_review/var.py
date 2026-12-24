# retraining with options; with the defaults it must reproduce retrain.py exactly
import sys,time,torch; sys.path.insert(0,'experiments/ding2'); from readout import *
D='/private/tmp/claude-501/s/578582102183/scratchpad/review_block/'
def run(w0,t,lr=.001,wd=.1,cap=3000,out='zero',free='all',short=0,head='new',seed=21,trace=0,outlr=None):
    """out: zero/random; free: all / layer (shared layer+output; codes frozen) / out ; short: share of ab-only questions; head: new (linear on state) / scores (small ReLU layer behind the old 60 scores)"""
    lab=TASK[t]; k=int(lab.max())+1; g=torch.Generator().manual_seed(seed); g2=torch.Generator().manual_seed(99); w=[x.clone().requires_grad_() for x in w0]; old=w0[5]
    if head=='new': O=torch.zeros(k,64) if out=='zero' else torch.randn(k,64,generator=g2)/8; top=[O.requires_grad_()]; F=lambda q:linear(states(w,q)[3],top[0])
    elif head=='mlp': top=[(torch.randn(256,64,generator=g2)/8).requires_grad_(),torch.zeros(256,requires_grad=True),torch.zeros(k,256,requires_grad=True)]; F=lambda q:linear(torch.relu(linear(states(w,q)[3],top[0],top[1])),top[2])
    else:
        top=[(torch.randn(256,60,generator=g2)/60**.5).requires_grad_(),torch.zeros(256,requires_grad=True),torch.zeros(k,256,requires_grad=True)]
        F=lambda q:linear(torch.relu(linear(torch.softmax(linear(states(w,q)[3],w[5]),1)*8,top[0],top[1])),top[2])
    body={'all':w if head=='scores' else  w[:5]+w[6:],'layer':w[1:5],'out':[]}[free]
    opt=torch.optim.AdamW([dict(params=top,lr=outlr or lr)]+([dict(params=body,lr=lr)] if body else []),weight_decay=wd,betas=(.9,.98))
    q=torch.randint(N,(4000,4),generator=g); ab=prod(T,q,0,4); y=lab[ab]; tr=[]; a=0; best=0
    for n in range(1,cap+1):
        p=torch.randint(N,(1024,4),generator=g); z=prod(T,p,0,4)
        if short: h=int(1024*short); z[:h]=T[p[:h,0],p[:h,1]]; p[:h,2:]=N
        opt.zero_grad(); ce(F(p),lab[z]).backward(); opt.step()
        if n%10==0:
            with torch.no_grad():
                a=(F(q).argmax(1)==y).float().mean().item(); best=max(best,a)
                if trace and n in(10,20,50,100,200,300,500,1000,2000,3000):
                    s=states(w,q)[3]; lin=(ridge(s[1000:],torch.eye(N)[ab[1000:]],s[:1000]).argmax(1)==ab[:1000]).float().mean(); tr.append('%d: new %.2f old answer %.2f g readable %.2f'%(n,a,(linear(s,old).argmax(1)==ab).float().mean(),lin))
            if a>=.95: break
    with torch.no_grad(): s=states(w,q)[3]; M=torch.stack([s[ab==c].mean(0) for c in range(N)]); sh=shares(M)
    return (n if a>=.95 else None),round(a,3),round(best,3),{k:round(v,2) for k,v in sh.items() if v>.05},tr,w
V={'mlp_frozen':dict(head='mlp',free='out',cap=10000),'mlp_all':dict(head='mlp',cap=3000),'mlp_all3':dict(head='mlp',lr=.0003,cap=10000),'s1d0L':dict(lr=.0001,wd=0.,cap=20000),'base':{},'random':dict(out='random'),'decay0':dict(wd=0.),'s3':dict(lr=.0003,cap=10000),'s1':dict(lr=.0001,cap=10000),'s3d0':dict(lr=.0003,wd=0.,cap=10000),'s1d0':dict(lr=.0001,wd=0.,cap=10000),'layer':dict(free='layer',cap=10000),'layer3':dict(free='layer',lr=.0003,cap=10000),
   'long':dict(cap=20000),'short':dict(short=.5,cap=10000),'short3':dict(short=.5,lr=.0003,cap=10000),'scores_frozen':dict(head='scores',free='out'),'scores_all':dict(head='scores'),'scores_all3':dict(head='scores',lr=.0003),'fastout':dict(lr=.0001,outlr=.01,cap=10000)}
if __name__=='__main__':   # var.py OUT TASK VARIANT,VARIANT FILE ...   (trace: VARIANT+t)
    o=open(sys.argv[1],'a')
    for f in sys.argv[4:]:
        for v in sys.argv[3].split(','):
            t0=time.time(); n,a,b,sh,tr,_=run(torch.load(D+f),sys.argv[2],trace=v[-2:]=='+t',**V[v.replace('+t','')]); print(f,sys.argv[2],v,'| .95 after',n,'| end',a,'best',b,'| final blocks',sh,'| %.0fs'%(time.time()-t0),*['\n      '+x for x in tr],file=o,flush=True)
