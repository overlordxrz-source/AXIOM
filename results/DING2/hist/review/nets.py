import torch,time
from hist_copy import *
t=time.time(); N=[]
for mu in (1,7,11):
    for s in range(11,15): N.append(practise(s,mu)); z=N[-1]; print(mu,s,z['t'],z['wave'],'%.2f'%z['share'],flush=True)
print('sec',time.time()-t)
torch.save([dict(sd=z['n'].state_dict(),cyc=z['cyc'],mu=z['mu'],t=z['t'],seed=z['seed'],wave=z['wave']) for z in N],'nets.pt')
j=torch.arange(P)
for mu in (7,11):  # exact symmetry of the task
    cyc=N[0]['cyc']; c2=cyc[(mu*j)%P]
    A={(int(cyc[k]),)+tuple(int(cyc[(k+mu*i)%P]) for i in range(1,9)) for k in range(P)}
    B={(int(c2[k]),)+tuple(int(c2[(k+i)%P]) for i in range(1,9)) for k in range(P)}
    print('steps of',mu,'on circle = steps of 1 on renamed circle:',A==B,len(A))
