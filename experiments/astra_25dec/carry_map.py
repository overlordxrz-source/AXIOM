"""CARRY_MAP (25 December 2026, after Astra's counterexample to the .05 rule).  Compare two maps of cheapest methods by what they are FOR: use the map of world B to choose the method in world A.
Loss at a price = (cost in A of the method that B's map names) / (lowest cost in A) - 1.  Number: the largest loss over all prices, after the best fit of names of methods, names of resources and units of B.  Same map everywhere -> 0, whatever hidden numbers differ.
Null: unrelated random tables in which every method wins somewhere.  Rival: the best single method of A, used at every price.
python3 carry_map.py KIND WINNERS PAIRS SEED"""
import sys,itertools as it,numpy as np
sys.argv+=['spread1','3','200','1'][len(sys.argv)-1:]; kind,k,N,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); R=np.random.default_rng(seed); W={'spread1':8,'spread3':16,'trade':12}[kind]
G=np.array([(a,b,20-a-b) for a in range(21) for b in range(21-a)])/20.-1/3; LP=np.exp(W*G)   # 231 price mixtures, even on a log scale
def norm(C): return C/np.exp(np.log(C).mean(0))
def draw():
    while 1:
        Z=R.normal(size=(k,3)); 
        if kind=='trade': Z-=Z.mean(1,keepdims=True)
        C=norm(np.exp({'spread1':1,'spread3':3,'trade':2}[kind]*Z)); w=(LP@C.T).argmin(1)
        if len(set(w))==k: return C
def loss(A,B,steps=(1.,.33,.11,.04)):
    cA=LP@A.T; rel=cA/cA.min(1,keepdims=True)-1; single=rel.max(0).min(); best=9e9; n=len(LP); r=np.arange(n)
    g=np.array(list(it.product(range(-5,6),repeat=2)))*1.0
    def score(Bq,L):                                              # Bq (k,3) columns in A's resource order; L (m,2) log units; returns for each m the winner of B, by B's own names
        s=np.exp(np.c_[L,np.zeros(len(L))]); return np.einsum('kc,mc,nc->mnk',Bq,s,LP).argmin(2)
    for q in it.permutations(range(3)):
        Bq=B[:,q]; cand=[(9e9,None,np.zeros(2))]; L=g; st=1.
        for z,step in enumerate(steps):
            w=score(Bq,L)                                         # (m,n)
            top=[]
            for p in it.permutations(range(k)):                   # method j of B is called p[j] in A
                m=rel[r[None],np.array(p)[w]].max(1); i=int(m.argmin()); top.append((m[i],p,L[i]))
            top.sort(key=lambda t:t[0]); cand=sorted(cand+top[:4],key=lambda t:t[0])[:4]
            if z+1<len(steps): L=np.concatenate([c[2]+steps[z+1]*np.array(list(it.product(range(-3,4),repeat=2))) for c in cand[:4]])
        best=min(best,cand[0][0])
    return best,single
if __name__=='__main__':
    A=draw(); U=np.exp(R.normal(size=3)*1.0); print('control, same table in other units, renamed: largest loss %.4f'%loss(A,(A*U)[R.permutation(k)][:,R.permutation(3)])[0])
    if k==3:
        I=np.array([(0,4,4),(1,2,3),(5,0,5)],float)+1; J=np.array([(0,8,8),(3,2,5),(7,0,7)],float)+1; print('Astra\'s pair, 1 added to every cost: largest loss %.4f'%loss(I,J)[0])
    x=np.array([loss(draw(),draw()) for _ in range(N)]); a,s=x.T
    print(kind,k,'winners',N,'unrelated pairs | largest loss at most 5%%: %.1f%%, 10%%: %.1f%%, 20%%: %.1f%% | median largest loss: carried map %.2f, best single method %.2f | carried map better than the best single method in %.0f%%'%(*(100*(a<=t).mean() for t in(.05,.1,.2)),np.median(a),np.median(s),100*(a<s).mean()),flush=True)
