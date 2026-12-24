"""own driver round depth.py's train(): adds share right on questions never drawn in training. args OUT job... ; STATE env"""
import sys,time,torch
sys.path.insert(0,'experiments/ding2'); import depth as Q
o=open(sys.argv[1],'a')
for J in sys.argv[2:]:
    w,s,d,l,arm,L,W,c,*z=J.split(':'); K=int(z[0]) if z else 4; c=int(c); t=time.time()
    f,_,m,ask,T,cu=Q.train(w,int(s),float(d),float(l),arm,int(L),int(W),c,K,each=c//10); g=torch.Generator().manual_seed(990000+int(s)); a2=Q.asker(w,T,K,g)
    with torch.no_grad():
        r=[]
        for k in range(2,K+1): q,y=a2(20000,k); r.append((f(q).argmax(1)==y).float().mean().item())
    print(w,'state',Q.H,'seed',s,'decay',d,'step',l,arm,'loops',L,'width',W,'upd',c,'K',K,'| bill',m,'| right',*['%.3f'%x for x in r],'| curve',*cu,'| %ds'%(time.time()-t),file=o,flush=True)
