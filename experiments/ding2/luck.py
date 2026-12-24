"""LUCK (exploratory): were the networks that failed in METHOD1 the ones that happened to start in a hard block?  retrains METHOD1's runs (same seeds, same numbers) and prints the final state's blocks.   python3 luck.py OUT PLACE:SEED ..."""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from readout import *
for J in sys.argv[2:]:
    p,s=J.split(':'); w=[x.detach() for x in train_placed(int(s),p,3,30000)[1]]; g=torch.Generator().manual_seed(12); q=torch.randint(N,(24000,4),generator=g); ans=prod(T,q,0,4)
    with torch.no_grad(): h=states(w,q)[3]; pr=linear(h,w[5]).argmax(1)
    E=w[0].reshape(4,61,64)[:,:60]; k={'left':0,'mid':1}[p]; print(J,'right %.3f'%(pr==ans).float().mean(),'| state',' '.join('%s:%.2f'%z for z in shares(torch.stack([h[ans==c].mean(0) for c in range(N)])).items()),'| codes of the first practised place',' '.join('%s:%.2f'%z for z in shares(E[k]@w[6][:,64*k:64*k+64].T).items()),file=open(sys.argv[1],'a'),flush=True)
