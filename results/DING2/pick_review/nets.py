import torch,glob,os; from own import *
torch.set_num_threads(1); R='/Users/overlord/Projects/AXIOM/scratch/ding2/'; TT=torch.tensor(T)
import re
MY='/private/tmp/claude-501/s/578582102183/scratchpad/review_pick/'
def load(n):
    if n.startswith('my_'): return [x.detach().float() for x in torch.load(MY+n+'.pt')]
    return [x.detach().float() for x in torch.load(R+('method1_review_weights/w_%s.pt'%n if not n.startswith('block') else n+'.pt'))]
def start(w,q): 
    e_=w[0].reshape(4,61,64); return torch.cat([e_[k][q[:,k]] for k in range(4)],1)@w[6].T
def step(w,h): return h+torch.clamp(h@w[1].T+w[2],min=0)@w[3].T+w[4]
def run(w,q,L): 
    h=[start(w,q)]
    for _ in range(L): h.append(step(w,h[-1]))
    return h
def answer(w,h): return h@w[5].T
def prod(q): return TT[TT[TT[q[:,0],q[:,1]],q[:,2]],q[:,3]]
if __name__=='__main__':
    g=torch.Generator().manual_seed(77); q=torch.randint(N,(24000,4),generator=g); y=prod(q); out={}
    names=[os.path.basename(f)[2:-3] for f in sorted(glob.glob(R+'method1_review_weights/w_*.pt'))]+['block_3_1','block_3_2','block_4_1','block_4_2','block_4_3','block_5_1','block_5_2','block_5_3_30000']
    for n in names:
        try: w=load(n); L=2 if n.endswith('_2') and not n.startswith('block') else 3; h=run(w,q,L)[-1]
        except Exception as ex: print(n,'skip',type(ex).__name__,str(ex)[:80]); continue
        a=answer(w,h).argmax(1); acc=(a==y).float().mean().item(); M=torch.stack([h[a==c].mean(0) for c in range(N)]).double().numpy(); M-=M.mean(0)
        sh=[((PR[b]@M)**2).sum()/(M**2).sum() for b in D]; print('%-18s right %.3f  final-state blocks 3,3\',4,5: '%(n,acc),np.round(sh,2)); 
        if acc>.95: X=M@M.T; out[n]=X/np.diag(X).mean()
    np.savez('kernels.npz',**out)
