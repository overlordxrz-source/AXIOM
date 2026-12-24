# 5pt or 6pt learned from random starts (block given), same training as the registered networks but the answers are the new question's.   scratch2.py OUT TASK BLOCK:SEED:SHORT(0/1):LR[:sched] ...
import sys,time,torch; sys.path.insert(0,'experiments/ding2'); from readout import *
o=open(sys.argv[1],'a'); t=sys.argv[2]; lab=TASK[t]; k=int(lab.max())+1
for J in sys.argv[3:]:
    b,sd,sh,lr,*c=J.split(':'); cap=int(c[0]) if c else 30000; lr=float(lr); t0=time.time(); g=torch.Generator().manual_seed(5*10**6+int(sd)); w,_,m=build('once',3,256,4,g); e=torch.arange(244).reshape(4,61)[:,:60]
    with torch.no_grad():
        w[5]=w[5][:k].clone().requires_grad_()
        if b!='free':
            for i in range(4): E=w[0][e[i]]; X=PR[b].float()@E; w[0][e[i]]=X*E.norm()/X.norm()
    opt=torch.optim.AdamW(w,lr=lr,weight_decay=.1,betas=(.9,.98)); g3=torch.Generator().manual_seed(21); q=torch.randint(N,(4000,4),generator=g3); y=lab[prod(T,q,0,4)]; n95=None; cu=[]
    for n in range(1,cap+1):
        p=torch.randint(N,(1024,4),generator=g); z=prod(T,p,0,4)
        if sh=='1': z[:512]=T[p[:512,0],p[:512,1]]; p[:512,2:]=N
        opt.zero_grad(); ce(linear(states(w,p)[3],w[5]),lab[z]).backward(); opt.step()
        if n%50==0:
            with torch.no_grad(): s=states(w,q)[3]; a=(linear(s,w[5]).argmax(1)==y).float().mean().item()
            if n%(cap//10)==0: cu.append('%.2f'%a)
            if a>=.95: n95=n; break
    with torch.no_grad(): ab=prod(T,q,0,4); M=torch.stack([s[ab==c].mean(0) for c in range(N)]); E=w[0].reshape(4,61,64)[:,:60]
    print(t,'from scratch, start block',b,'seed',sd,'short questions',sh,'step',lr,'| .95 after',n95,'| end %.3f'%a,'| curve',*cu,'| final blocks',{r:round(v,2) for r,v in shares(M).items() if v>.05},'| codes',[max(shares(E[i]@w[6][:,64*i:64*i+64].T).items(),key=lambda z:z[1])[0] for i in range(4)],'| %.0fs'%(time.time()-t0),file=o,flush=True)
