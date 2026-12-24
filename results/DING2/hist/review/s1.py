from swapx import *
t=time.time()
pairs=[(A,B) for A in R for B in R if A is not B]
diff=[(a,b) for a,b in pairs if a['mu']!=b['mu']]
HN={id(z):nat(z) for z in R}
print('replay: different practice %.3f all pairs %.3f'%(mean(score(HN[id(a)],b) for a,b in diff),mean(score(HN[id(a)],b) for a,b in pairs)))
det=[score(HN[id(a)],b,detail=True) for a,b in pairs]
print('trained donor: right at loop 3 (read at once),4..8:',[round(x,3) for x in torch.stack([d[1] for d in det]).mean(0).tolist()])
off=torch.cat([d[2] for d in det]).abs(); print('trained donor: share of answers off by 0,1,2,3 native steps',[round((off==k).float().mean().item(),3) for k in range(4)],'chance .017 .034 .034 .034')
print('CEILING self-swap held out %.3f'%mean(score(HN[id(b)],b) for b in R), 'fitted on all, no hold-out, true state:',1.0)
def nb(b,ks,w):
    H=nat(b); h=sum(wi*H[(p+k)%P] for k,wi in zip(ks,w))
    with torch.no_grad(): o=b['n'].go(h,5)[0]
    return mean((o[i].argmax(-1)==b['cyc'][(b['mu']*(p+L+i+1))%P]).float().mean().item() for i in range(5))
print('NO DONOR: mean of the two neighbours %.3f'%mean(nb(b,(-1,1),(.5,.5)) for b in R),' cubic from four neighbours %.3f'%mean(nb(b,(-2,-1,1,2),(-1/6,4/6,4/6,-1/6)) for b in R))
print('donor table before any loop %.3f'%mean(score(nat(a,0),b) for a,b in pairs))
for l in (1,2): print('donor after loop',l,'%.3f'%mean(score(nat(a,l),b) for a,b in pairs))
def hand(n,X): 
    print(n,'right alignment %.3f'%mean(score(X,b) for b in R),'| wrong renaming r=2: %.3f r=5: %.3f'%(mean(score(X,b,r=2) for b in R),mean(score(X,b,r=5) for b in R)),flush=True)
for f in (1,3,4,5): hand('HAND single wave %d'%f,pad(waves([f])))
for K in (3,5,8,10,12,15,20,25,29): hand('HAND waves 1..%d equal'%K,pad(waves(list(range(1,K+1)))))
for w in (1,2,3,4,6):
    d=torch.minimum((p[:,None]-p)%P,(p-p[:,None])%P).float(); K_=torch.exp(-d**2/2/w**2)
    e,V=torch.linalg.eigh(K_); root=V@torch.diag(e.clamp_min(0).sqrt())@V.T
    print('HAND random smooth curve in 64 dims, width %d: '%w+'%.3f'%mean(score(root@torch.randn(P,D),b) for b in R for _ in range(4)),flush=True)
print('random vectors %.3f'%mean(score(torch.randn(P,D),b) for b in R for _ in range(4)))
print('sec',time.time()-t)
