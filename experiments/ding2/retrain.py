"""RETRAIN (exploratory): new question (5pt, 6pt) learned with ALL weights free, unlimited fresh examples, new output layer started at zero.  Printed: updates of 1,024 examples until .95 right on 4,000 fresh questions (checked every 10), cap 3,000; step .001.
python3 retrain.py OUT WEIGHTFILES"""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from readout import *
def retrain(w0,t,lr=.001,cap=3000,seed=21):
    lab=TASK[t]; g=torch.Generator().manual_seed(seed); w=[x.clone().requires_grad_() for x in w0]; w[5]=torch.zeros(int(lab.max())+1,64,requires_grad=True); opt=torch.optim.AdamW(w,lr=lr,weight_decay=.1,betas=(.9,.98)); q=torch.randint(N,(4000,4),generator=g); y=lab[prod(T,q,0,4)]; F=lambda q:linear(states(w,q)[3],w[5]); early=[]; a=0
    for n in range(1,cap+1):
        p=torch.randint(N,(1024,4),generator=g); opt.zero_grad(); ce(F(p),lab[prod(T,p,0,4)]).backward(); opt.step()
        if n%10==0:
            with torch.no_grad(): a=(F(q).argmax(1)==y).float().mean().item()
            if n in (10,50): early.append('%.2f'%a)
            if a>=.95: return n,early,a
    return None,early,a
if __name__=='__main__':
    o=open(sys.argv[1],'a')
    for f in sys.argv[2:]:
        r=[]
        for t in ('5pt','6pt'): n,early,a=retrain(torch.load(f),t); r.append('%s .95 after %s (after 10 and 50: %s)'%(t,n,' '.join(early)))
        print('%-16s'%f.split('/')[-1][:-3],' | '.join(r),file=o,flush=True)
