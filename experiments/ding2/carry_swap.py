"""CARRY with renaming (exploratory): the receiver sees symbols and answers renamed by the symmetry s of A5 that exchanges blocks 3 and 3' (and keeps 4 and 5).  Same fits as carry.py.   python3 carry_swap.py OUT RECEIVER:DONOR ..."""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from carry import *; from blocks import PR,od,e
def spread(a,b,x,y):
    m={e:e}; Q=[e]
    while Q:
        u=Q.pop()
        for p,q in((a,x),(b,y)):
            v,z=int(T[u,p]),int(T[m[u],q])
            if v in m:
                if m[v]!=z: return None
            else: m[v]=z; Q.append(v)
    return torch.tensor([m[i] for i in range(N)]) if len(m)==N and len(set(m.values()))==N else None
def swap():
    a=od.index(2)
    for b in range(N):
        if od[b]==5 and spread(a,b,a,b) is not None: break
    for x in range(N):
        for y in range(N):
            if od[x]==2 and od[y]==5:
                s=spread(a,b,x,y)
                if s is not None and torch.allclose(PR['3'][s][:,s],PR["3'"],atol=1e-9): return s
if __name__=='__main__':
    s=swap(); assert (s[T]==T[s][:,s]).all() and torch.allclose(PR['4'][s][:,s],PR['4'],atol=1e-9) and torch.allclose(PR['5'][s][:,s],PR['5'],atol=1e-9); o=open(sys.argv[1],'a')
    for J in sys.argv[2:]:
        R,d=J.split(':'); r,w=net(R),net(d); g=torch.Generator().manual_seed(9); Q,q=torch.randint(N,(60000,4),generator=g),torch.randint(N,(8000,4),generator=g); y=s[prod(T,q,0,4)]
        with torch.no_grad(): X,Y,x=states(w,Q),states(r,s[Q]),states(w,q); sc=lambda M,b,i:(linear(go(r,linear(x[i],M,b),i),r[5]).argmax(1)==y).float().mean().item()
        res=[]
        for i in (0,1,2):
            M,b=fit(X[i],Y[i]); c=sc(M,b,i); M,b=M.clone().requires_grad_(),b.clone().requires_grad_(); opt=torch.optim.Adam([M,b],lr=.003)
            for n in range(1500):
                for z in opt.param_groups: z['lr']=.003*(1-n/1500)
                p=torch.randint(N,(1024,4),generator=g)
                with torch.no_grad(): h=states(w,p)[i]
                L=ce(linear(go(r,linear(h,M,b),i),r[5]),s[prod(T,p,0,4)]); opt.zero_grad(); L.backward(); opt.step()
            with torch.no_grad(): res.append('after step %d copy %.2f use %.2f'%(i,c,sc(M,b,i)))
        print('renamed 3<->3\' | receiver',R,'| donor',d,'|',' | '.join(res),file=o,flush=True)
