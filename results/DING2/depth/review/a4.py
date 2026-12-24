"""A4 x Z5: exact floor of the class-only solver; one-loop networks: share in the right class, share right inside the class. Plus seen/unseen split of the 4-symbol test. args OUT job..."""
import sys,torch,itertools
sys.path.insert(0,'experiments/ding2'); import depth as Q
from wait1 import table
def classes(T):
    # commutator subgroup by closure, then cosets
    n=60; e=[x for x in range(n) if T[x,x]==x][0]; inv=[int((T[x]==e).nonzero()) for x in range(n)]
    S={int(T[T[a,b],T[inv[a],inv[b]]]) for a in range(n) for b in range(n)}
    while True:
        S2=S|{int(T[a,b]) for a in S for b in S}
        if S2==S: break
        S=S2
    c=[-1]*n; m=0
    for x in range(n):
        if c[x]<0:
            for s in S: c[int(T[x,s])]=m
            m+=1
    return torch.tensor(c),len(S),m
def seen(s,arm,L,W,c,world):
    g=torch.Generator().manual_seed(3*10**6+s); T=table(world); Q.build(arm,L,W,4,g); ask=Q.asker(world,T,4,g); P=torch.tensor([216000,3600,60,1]); S=torch.zeros(60**4,dtype=torch.bool)
    for _ in range(c):
        for k in (2,3,4): q,_y=ask(1024//3,k)
        S[(q*P).sum(1)]=True
    return S,P
if __name__=='__main__':
    o=open(sys.argv[1],'a')
    for w in ('a5','a4z5'):
        c,s,m=classes(table(w)); print(w,'commutator subgroup',s,'elements,',m,'classes: class-only floor 1/%d = %.4f'%(s,1/s),file=o,flush=True)
    for J in sys.argv[2:]:
        w,s,d,l,arm,L,W,c=J.split(':'); s,L,W,c=int(s),int(L),int(W),int(c)
        f,_,m,ask,T,cu=Q.train(w,s,float(d),float(l),arm,L,W,c); g=torch.Generator().manual_seed(880000+s); q,y=Q.asker(w,T,4,g)(40000,4); cl,_,_=classes(T)
        with torch.no_grad(): a=f(q).argmax(1)
        hit=a==y; inc=cl[a]==cl[y]; S,P=seen(s,arm,L,W,c,w); z=S[(q*P).sum(1)]
        PP=torch.tensor(list(itertools.permutations(range(4)))); r=q[:,PP]; v=r[:,:,0]
        for i in (1,2,3): v=T[v,r[:,:,i]]
        oth=(a[:,None]==v).any(1); bad=~hit; dist=torch.tensor([len(set(x)) for x in v.tolist()]).float(); sz=60//(int(cl.max())+1)
        print(J,'| right %.3f'%hit.float().mean(),'| right class %.3f'%inc.float().mean(),'| right given right class %.3f'%(hit&inc).float().sum().div(inc.sum()),'| wrong answers: in right class %.3f, right for another order %.3f, expected if random inside class %.3f'%(inc[bad].float().mean(),oth[bad].float().mean(),((dist[bad]-1)/(sz-1)).mean()),'| share of test already seen in training %.3f; right on seen %.3f, never seen %.3f'%(z.float().mean(),hit[z].float().mean(),hit[~z].float().mean()),file=o,flush=True)
