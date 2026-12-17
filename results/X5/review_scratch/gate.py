"""Would the gate accept near-miss tables if the search found the intended symbols? No search; saved bodies, then registered polish from those symbols."""
import sys; A=sys.argv; sys.argv=[A[0],A[1],'none']; sys.path.insert(0,A[1]); src=open(A[1]+'/near.py').read().split("if sys.argv[2]=='plan'")[0]; exec(src)
for n in ('add~12','add~18','add~40','sub~18'):
    R,T,T0=make(n,7701); p=np.random.default_rng(77017).permutation(N); U=np.empty(N); U[p]=I/N; g,v,u=split(7701); o=[]
    with torch.no_grad():
        for b in range(5500,5508): q,Rs=body(b); a=answers(q,Rs['back'][0],PLACE[n[:3]],q.table(torch.tensor(U,dtype=torch.float32)))==T; o.append((round(float(a[v].mean()),3),round(float(a[u].mean()),3)))
    print(n,'(validation, scored) with true symbols by body',o)
q,Rs=body(5504); m=G.Net(N)
with torch.no_grad():
    for x,y in zip(m.body_parameters(),q.net.body_parameters(),strict=True): x.copy_(y)
for p_ in m.parameters(): p_.requires_grad_(False)
for n in ('add~12','add~18','sub~18'):
    R,T,T0=make(n,7701); c=PLACE[n[:3]]; E=q.table(torch.tensor(U,dtype=torch.float32)); z,_=XR.snap(P.Composed(m,Rs['back'][0],XR.SLOT[c]),q,T,7701,E); print(n,'snap+polish from true symbols',z)
