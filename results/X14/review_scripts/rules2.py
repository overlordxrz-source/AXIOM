import sys,numpy as np,torch; sys.path.insert(0,sys.argv[1]); from own import *
import amortise as A
sys.path.insert(0,'experiments/x14')
bl=E.blind().RULES; print(list(bl)); out={}
for s in range(6):
    tr,_,_,_=E.rules(s,bl); new=__import__('x14').askedrules(s)[:10]
    r=np.random.default_rng([88,s]); a,b=pop(r,1500),pop(r,1500); n=len(A.FT); cand=r.permutation(n)[:20000]; kv=lambda ids,x:np.concatenate([E.kmany(torch.tensor(ids[i:i+2000]),x) for i in range(0,len(ids),2000)],1)
    Y=(kv(cand,a)<kv(cand,b)).astype(np.float32)*2-1; Z=(E.kmany(tr,a)<E.kmany(tr,b)).astype(np.float32)*2-1; ag=.5+.5*np.abs(Y.T@Z/1500).max(1); bal=np.abs(Y.mean(0))<.4
    bY=np.stack([k(a)<k(b) for k in bl.values()],1)*2.-1; bag=.5+.5*np.abs(bY.T@Z/1500).max(1); nY=(E.kmany(new,a)<E.kmany(new,b))*2.-1; nag=.5+.5*np.abs(nY.T@Z/1500).max(1)
    ok=np.where(bal&(ag<.80))[0]; sel=[]; 
    for i in ok:
        if all(abs((Y[:,i]*Y[:,j]).mean())<.8 for j in sel): sel.append(i)
        if len(sel)==10: break
    out[f'far{s}']=cand[sel]; out[f'new{s}']=new.numpy(); out[f'old{s}']=tr[:10].numpy(); out[f'nag{s}']=nag; out[f'bag{s}']=bag; out[f'fag{s}']=ag[sel]
    print(s,'grammar',n,'balanced and <80%:',len(ok),'of',bal.sum(),'| far agreement',ag[sel].round(2),'| registered new',nag.round(2),'| X10 blind rules',bag.round(2),flush=True); del Y
np.savez(sys.argv[1]+'/rules.npz',**out)
