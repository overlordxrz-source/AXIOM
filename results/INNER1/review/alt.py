"""measures listed in PLAN.txt before this was run"""
import numpy as np, sys, os
from own import *
O='/private/tmp/claude-501/s/723110316957/scratchpad/review_inner1/'
A={k:np.load(I+k+'.npy',mmap_mode='r') for k in('bare','plain','bare_mixed','plain_mixed')}
wb,wp=place(tfidf(T['bare']))<=5,place(tfidf(T['plain']))<=5
nw=np.load(O+'normw.npy').astype(float) if os.path.exists(O+'normw.npy') else None
X=np.array(A['bare'][:,42],dtype=float); C=X-X.mean(0); s=np.sort((C**2).sum(0))[::-1]; print('step 42 bare: share of centred squared length in the largest 1/3/10/30 components',[round(s[:k].sum()/s.sum(),3) for k in(1,3,10,30)],'largest components',np.argsort((C**2).sum(0))[::-1][:4])
for l in(1,2,10,22,23,24,30): Y=np.array(A['bare'][:,l],dtype=float); C=Y-Y.mean(0); s=np.sort((C**2).sum(0))[::-1]; print('   step',l,[round(s[:k].sum()/s.sum(),3) for k in(1,3,10,30)])
def ranks(X): return X.argsort(0).argsort(0).astype(float)
def drop(k):
    def f(X): v=X.var(0); keep=np.argsort(v)[:len(v)-k]; return X[:,keep]
    return f
F={'A plain':lambda X:X,'B /spread':lambda X:(X-X.mean(0))/(X.std(0)+1e-9),'C ranks':ranks,'D1':drop(1),'D3':drop(3),'D10':drop(10),'D30':drop(30),'F length 1 first':lambda X:X/np.linalg.norm(X,axis=1,keepdims=True)}
if nw is not None: F['E norm weight']=lambda X:X*nw
sh=lambda z:f'{z[0]}-{z[1]} p {z[2]:.4f}'
for n,f in F.items():
    R={(k,l):place(cos(f(np.array(A[k][:,l],dtype=float)))) for k in A for l in range(45)}
    m=[np.mean(1/R['bare',l][devs]) for l in range(45)]; L=int(np.argmax(m)); v1=[links_test(R['bare',l]<=5,wb) for l in range(45)]; v2=[links_test(R['bare',l]<=5,R['bare_mixed',l]<=5) for l in range(45)]
    for l,w in((42,'step 42 '),(L,'re-chosen')):
        g={k:int((R[k,l]<=5)[decs].sum()) for k in A}
        print(f"{n:17s} {w} l={l:2d} mrr {m[l]:.3f} bare {g['bare']} plain {g['plain']} mixed {g['bare_mixed']}/{g['plain_mixed']} | V1 {sh(v1[l])} | V2 {sh(v2[l])} | plain vs words {sh(links_test(R['plain',l]<=5,wp))}")
    b=[int((R['bare',l]<=5)[decs].sum()) for l in range(45)]; print('      best bare over all steps',max(b),'at',int(np.argmax(b)),'smallest p V1 %.3f'%min(x[2] for x in v1),'| steps with V2 p<=.05:',sum(x[2]<=.05 for x in v2),flush=True)
    np.savez(O+'R_'+n.split()[0]+('_' if n[0]!='D' else '')+'.npz',**{f'{k}__{l}':v for (k,l),v in R.items()})
