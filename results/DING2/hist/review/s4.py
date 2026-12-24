from swapx import *
import hist_copy as hc
torch.manual_seed(3)
class Fake:   # a donor without any training or loops: symbol at place v gets a point of a smooth random curve
    def __init__(s,T): s.T=T
    def x(s,sym): return s.T[sym]
    def go(s,h,n): return None,[h]
d=torch.minimum((p[:,None]-p)%P,(p-p[:,None])%P).float()
for w in (2,4):
    e,V=torch.linalg.eigh(torch.exp(-d**2/2/w**2)); root=V@torch.diag(e.clamp_min(0).sqrt())@V.T; hit=n=0; pr=[]; sh=[]
    for mu in (1,7,11):
        for k in range(2):
            cyc=torch.randperm(P); T=torch.empty(P,D); T[cyc[(mu*p)%P]]=root@torch.randn(P,D); A=dict(n=Fake(T),cyc=cyc,mu=mu)
            for B in R:
                if B['mu']==mu: continue
                r=[hc.swap(A,B,m) for m in range(1,30)]; m=B['mu']*pow(mu,-1,P)%P; m=min(m,P-m); pr.append(r[m-1]); hit+=max(range(29),key=lambda i:r[i])+1==m; n+=1; sh.append(hc.swap(A,B,m,True))
    print('author function, UNTRAINED smooth curve width',w,': best m is the forecast in',hit,'of',n,'| right %.3f'%mean(pr),'| shuffled %.3f'%mean(sh),flush=True)
