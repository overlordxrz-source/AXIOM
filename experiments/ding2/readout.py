"""READOUT (exploratory): does the building block a network happens to use decide which new question it learns fast?
New questions about the product g = a*b*c*d: where does g send one point, when A5 moves 5 points (lives in blocks 1+4), 6 points (1+5), 12 points (1+3+3'+5).  Mathematics fixed beforehand; the networks never saw these questions.
Frozen network, n example questions, a linear reader (ridge) on the final state; tested on 4,000 fresh questions; mean of 10 draws.
Second reading: the same reader on the network's 60 answer scores (a fixed linear view of the state that drops leftovers of a, b, c, d).
Rival 'lookup': remember the new answer for each of the 60 old answers the network itself gives (unseen: commonest).  Controls: untrained network; hand-made code of each block (exact matrices from the projector) as upper bound.
python3 readout.py WEIGHTFILES"""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from carry import *; from blocks import PR,shares,inv
def closure(gs):
    S={int((T==torch.arange(N)).all(1).nonzero()[0])}
    while True:
        U=S|{int(T[a,b]) for a in S for b in gs}
        if U==S: return S
        S=U
def cosets(size):
    g=torch.Generator().manual_seed(1)
    while True:
        H=closure(torch.randint(N,(2,),generator=g).tolist())
        if len(H)==size: break
    lab=torch.full((N,),-1); k=0
    for x in range(N):
        if lab[x]<0:
            for h in H: lab[T[x,h]]=k
            k+=1
    return lab
TASK={'5pt':cosets(12),'6pt':cosets(10),'12pt':cosets(5)}; NS=(10,20,40,80,160,320)
def ridge(X,Y,x):
    m=X.mean(0); s=(X-m).pow(2).sum(1).mean().sqrt(); X,x=(X-m)/s,(x-m)/s; my=Y.mean(0); K=X@X.T+1e-3*torch.eye(len(X)); return x@X.T@torch.linalg.solve(K,Y-my)+my
def curve(h,ans,lab,g):
    k=int(lab.max())+1; r=[]
    for n in NS:
        z=0
        for _ in range(10): i=torch.randint(4000,len(h),(n,),generator=g); z+=(ridge(h[i],torch.eye(k)[lab[ans[i]]],h[:4000]).argmax(1)==lab[ans[:4000]]).float().mean().item()/10
        r.append(z)
    return r
def lookup(pred,ans,lab,g):
    r=[]
    for n in NS:
        z=0
        for _ in range(10):
            i=torch.randint(4000,len(pred),(n,),generator=g); t=torch.full((N,),int(lab[ans[i]].mode()[0])); t[pred[i]]=lab[ans[i]]; z+=(t[pred[:4000]]==lab[ans[:4000]]).float().mean().item()/10
        r.append(z)
    return r
if __name__=='__main__':
    g=torch.Generator().manual_seed(12); q=torch.randint(N,(24000,4),generator=g); ans=prod(T,q,0,4); F=lambda r:' '.join('%.2f'%v for v in r)
    print('examples',NS)
    for t,lab in TASK.items(): print('question',t,'lives in',{k:round(float(((PR[k]@torch.eye(int(lab.max())+1,dtype=torch.double)[lab])**2).sum()/((torch.eye(int(lab.max())+1,dtype=torch.double)[lab]-1/(lab.max()+1))**2).sum()),2) for k in PR if k!='1'})
    for b in ('3',"3'",'4','5'):
        C=PR[b].float()[ans]; print('hand-made block %-3s'%b,' | '.join('%s %s'%(t,F(curve(C,ans,lab,g))) for t,lab in TASK.items()))
    for f in ['raw']+sys.argv[1:]:
        w=net('raw_1') if f=='raw' else torch.load(f)
        with torch.no_grad(): h=states(w,q)[3]; pr=linear(h,w[5]).argmax(1)
        acc=(pr==ans).float().mean().item(); M=torch.stack([h[ans==c].mean(0) for c in range(N)]); s=shares(M); print('%-14s right %.3f final state in blocks %s | '%(f.split('w_')[-1][:-3],acc,' '.join('%s:%.2f'%z for z in s.items())),' | '.join('%s %s'%(t,F(curve(h,ans,lab,g))) for t,lab in TASK.items()),flush=True)
        print('   from its 60 answer scores | ',' | '.join('%s %s'%(t,F(curve(linear(h,w[5]),ans,lab,g))) for t,lab in TASK.items()),flush=True)
        if f==sys.argv[1]: print('lookup on own answers      ',' | '.join('%s %s'%(t,F(lookup(pr,ans,lab,g))) for t,lab in TASK.items()))
