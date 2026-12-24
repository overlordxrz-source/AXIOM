"""Registered run BLOCK1.  python3 block1.py OUT BLOCK:SEED ...   30,000 updates with the given starting block, then two new questions with all weights free (step .001 = rule, .003 = reported beside)"""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from block import *; from retrain import retrain
if __name__=='__main__':
    for J in sys.argv[2:]:
        b,s=J.split(':'); w=train_block(b,int(s),30000); g=torch.Generator().manual_seed(12); q=torch.randint(N,(24000,4),generator=g); ans=prod(T,q,0,4)
        with torch.no_grad(): h=states(w,q)[3]; pr=linear(h,w[5]).argmax(1)
        s_=shares(torch.stack([h[ans==c].mean(0) for c in range(N)])); r=[]
        for t in ('5pt','6pt'):
            lab=TASK[t]; tab=torch.stack([torch.bincount(lab[ans[4000:][pr[4000:]==c]],minlength=int(lab.max())+1).argmax() for c in range(N)]); r.append('%s table %.3f'%(t,(tab[pr[:4000]]==lab[ans[:4000]]).float().mean()))
            for lr in (.001,.003): n,e,a=retrain(w,t,lr); r.append('%s step %g after %s end %.3f'%(t,lr,n,a))
        print('block',b,'seed',s,'| right %.3f'%(pr==ans).float().mean(),'| state',' '.join('%s:%.2f'%z for z in s_.items()),'|',' | '.join(r),file=open(sys.argv[1],'a'),flush=True)
