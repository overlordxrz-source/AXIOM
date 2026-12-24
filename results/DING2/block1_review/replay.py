# replay of registered networks with the project's own training function; weights saved in the review folder only
import sys,time; sys.path.insert(0,'experiments/ding2'); sys.argv=[sys.argv[0]]+sys.argv[1:]
from block import *; from retrain import retrain
D='/private/tmp/claude-501/s/578582102183/scratchpad/review_block/'
for J in sys.argv[2:]:
    b,s=J.split(':'); t0=time.time(); w=train_block(b,int(s),30000); torch.save(w,D+'n_%s_%s.pt'%(b,s))
    g=torch.Generator().manual_seed(12); q=torch.randint(N,(24000,4),generator=g); ans=prod(T,q,0,4)
    with torch.no_grad(): pr=linear(states(w,q)[3],w[5]).argmax(1)
    r=[(t,lr,retrain(w,t,lr)) for t in('5pt','6pt') for lr in(.001,)] if sys.argv[1]=='full' else []
    print(J,'right %.3f'%(pr==ans).float().mean(),r,'%.0fs'%(time.time()-t0),flush=True)
