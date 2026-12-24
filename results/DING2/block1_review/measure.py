import sys,itertools,torch; sys.path.insert(0,'experiments/ding2'); from readout import *; from blocks import CH,kind,e
R='/private/tmp/claude-501/s/578582102183/scratchpad/review_block/'
# own group: permutations of 0..4 composed (a after b); own table compared with T
ev=lambda p:sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0
G=[p for p in itertools.permutations(range(5)) if ev(p)]; ix={p:i for i,p in enumerate(G)}; mul=lambda a,b:tuple(a[b[i]] for i in range(5))
print('table is composition',all(ix[mul(G[i],G[j])]==int(T[i,j]) for i in range(60) for j in range(60)))
I=torch.eye(N,dtype=torch.double); L={r:sum(I[T[g]]*c[kind[g]]*c[1]/N for g in range(N)) for r,c in CH.items()}
print('right against left projector, largest difference',max(float((PR[r]-L[r]).abs().max()) for r in PR))
s=(1,0,2,3,4); si=s; co=[ix[mul(mul(s,p),si)] for p in G]; P=I[co]
print('odd conjugation keeps the table',all(co[int(T[i,j])]==int(T[co[i],co[j]]) for i in range(60) for j in range(60)),'| 3 -> 3\'',float((P@PR['3']@P.T-PR["3'"]).abs().max()),'| 4->4',float((P@PR['4']@P.T-PR['4']).abs().max()),'| 5->5',float((P@PR['5']@P.T-PR['5']).abs().max()))
for t in('5pt','6pt'):
    lab=TASK[t]; m={(int(lab[i]),int(lab[co[i]])) for i in range(60)}; print(t,'classes',int(lab.max())+1,'question goes to itself under the symmetry up to renaming',len(m)==int(lab.max())+1)
    pts=[p for p in range(5) if all((G[i][p]==G[j][p])==(int(lab[i])==int(lab[j])) for i in range(60) for j in range(60))]; print('   = where g sends point',pts)
O=torch.randn(40,60).double()
def coef(b):   # exact matrices of the block: functions of g spanned by the projector
    U,S,V=torch.linalg.svd(PR[b]); return U[:,S>.5]
print('largest overlap of block functions 3/4, 3/5, 4/5',[float((coef(a).T@coef(b)).abs().max()) for a,b in(('3','4'),('3','5'),('4','5'))])
q=torch.randint(N,(24000,4),generator=torch.Generator().manual_seed(12)); ans=prod(T,q,0,4)
import os
for f in sys.argv[1:]:
    w=torch.load(f)
    with torch.no_grad():
        S=states(w,q); h=S[3]; pr=linear(h,w[5]).argmax(1); out=[]
        for h in S:
            M=torch.stack([h[ans==c].mean(0) for c in range(N)]); mu=h.mean(0); tot=((h-mu)**2).sum(1).mean(); wi=((h-M[ans])**2).sum(1).mean(); out.append('%.2f'%(1-wi/tot*400/399))
        h=S[3]; X=h[4000:]; r={}
        for t in('5pt','6pt'):
            lab=TASK[t]; r[t]=(ridge(X[:12000].double(),torch.eye(int(lab.max())+1).double()[lab[ans[4000:16000]]],h[:4000].double()).argmax(1)==lab[ans[:4000]]).float().mean().item()
        E=w[0].reshape(4,61,64)[:,:60]
    print(os.path.basename(f),'right %.3f'%(pr==ans).float().mean(),'| class means in',{k:round(v,2) for k,v in shares(M).items() if v>.005},'| share of the state\'s variance explained by g after steps 0..3',*out,'| linear reader on final state, 12,000 examples',{k:round(v,2) for k,v in r.items()},'| codes',[max(shares(E[k]@w[6][:,64*k:64*k+64].T).items(),key=lambda z:z[1])[0] for k in range(4)],flush=True)
