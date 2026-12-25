"""SAME_MAP (25 December 2026, question C): how much does it mean if two problems agree not only in the SHAPE of their price map but in its NUMBERS?
A table = k strategies x 3 costs.  Changing the unit of a resource multiplies a column, a cost common to all strategies adds a constant to a column; neither tells the problems apart.
What is left of a column: the order of the strategies and the places of the middle ones between cheapest (0) and dearest (1).  "Same numbers" = same orders and all places within TOL, after renaming strategies (and, or not, resources).
Second question: costs known only as powers of the problem size (0, 1/2, 1, 3/2, 2): same table after adding a constant to each column.
python3 experiments/borders_exact.py N SEED WINNERS   (N pairs of tables; ends with the controls)"""
import sys,itertools,numpy as np
n,seed=int(sys.argv[1]),int(sys.argv[2]); R=np.random.default_rng(seed); G=np.array([(a,b,40-a-b) for a in range(41) for b in range(41-a)])/40.
lp=np.vstack([np.exp(8*(G-1/3))]); lp/=lp.sum(1,keepdims=True)          # price mixtures, evenly spread on a log scale
def winners(C,trop=False):                                              # does every strategy win somewhere?  (n,k,3)
    if trop: Q=(G-1/3)*18; s=np.full((len(C),C.shape[1]),False); B=(C[:,None]+Q[None,:,None]).max(3)
    else: s=np.full((len(C),C.shape[1]),False); B=np.einsum('nks,ps->npk',C,lp)
    w=B.argmin(2); m=np.sort(B,2); ok=m[:,:,1]-m[:,:,0]>1e-9
    for i in range(C.shape[1]): s[:,i]=((w==i)&ok).any(1)
    return s.all(1)
def draw(kind,k):
    out=[];c=0
    while c<n:
        if kind=='power': C=R.integers(0,5,(20000,k,3))/2.; ok=winners(C[:4000],True); C=C[:4000][ok]
        else:
            Z=R.normal(size=(4000,k,3))
            if kind=='trade': Z-=Z.mean(2,keepdims=True)                 # strict trade-off: what one resource saves the others pay
            C=np.exp({'spread1':1,'spread3':3,'trade':2}[kind]*Z); C=C[winners(C)]
        out.append(C); c+=len(C)
    return np.concatenate(out)[:n]
def places(C): lo,hi=C.min(1,keepdims=True),C.max(1,keepdims=True); return (C-lo)/(hi-lo+1e-300)
def agree(A,B,tol,ren):
    k=A.shape[1]; r=np.zeros(len(A),bool)
    for p in itertools.permutations(range(k)):
        for q in (itertools.permutations(range(3)) if ren else [(0,1,2)]): r|=(np.abs(A-B[:,p][:,:,q])<=tol).all((1,2))
    return r.mean()
if __name__=='__main__':
    for k in [int(sys.argv[3])]:
        for kind in ('spread1','spread3','trade'):
            A,B=places(draw(kind,k)),places(draw(kind,k))
            print(k,'winners |',kind.ljust(7),'| resources renamed: within .05 %.3f%%, within .1 %.3f%%'%(100*agree(A,B,.05,1),100*agree(A,B,.1,1)),'| names fixed: %.3f%%, %.3f%%'%(100*agree(A,B,.05,0),100*agree(A,B,.1,0)),flush=True)
        A,B=draw('power',k),draw('power',k); s=lambda C:C-C.min(1,keepdims=True)
        print(k,'winners | powers  | same table: resources renamed %.2f%%, names fixed %.2f%%'%(100*agree(s(A),s(B),1e-6,1),100*agree(s(A),s(B),1e-6,0)),flush=True)
    A=draw('spread1',3); U=np.exp(R.normal(size=(n,1,3))*3); O=np.exp(R.normal(size=(n,1,3))*2); B=(A*U+O)[:,[2,0,1]][:,:,[1,2,0]]
    print('control: same table, other units, common costs added, renamed: %.1f%% | same with 30%% noise on every cost: %.1f%%'%(100*agree(places(A),places(B),.05,1),100*agree(places(A),places(A*np.exp(.3*R.normal(size=A.shape))),.1,1)))
