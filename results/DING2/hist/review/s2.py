from swapx import *
import hist_copy as hc
t=time.time(); pairs=[(A,B) for A in R for B in R if A is not B]; diff=[(a,b) for a,b in pairs if a['mu']!=b['mu']]; H={(z['mu'],z['seed']):nat(z) for z in R}; h=lambda z:H[(z['mu'],z['seed'])]
# replay with the author's own function: first and last lines of fresh.txt
for a,b in ((R[11],R[8]),(R[11],R[9]),(R[11],R[7])):
    m=b['mu']*pow(a['mu'],-1,P)%P; m=min(m,P-m); print('author function replay',a['mu'],a['seed'],'->',b['mu'],b['seed'],'m',m,'%.2f'%hc.swap(a,b,m))
print('base %.3f'%mean(score(h(a),b) for a,b in pairs))
for c in (1,5,12,20,29,40): print('shifted by',c,'steps: trained %.3f'%mean(score(h(a),b,c=c) for a,b in pairs))
print('reversed circle: trained %.3f  reversed and shifted by 12: %.3f'%(mean(score(h(a),b,r=-1) for a,b in pairs),mean(score(h(a),b,r=-1,c=12) for a,b in pairs)))
for l in range(0,9): print('donor after loop',l,'%.3f'%mean(score(nat(a,l),b) for a,b in pairs))
for lam in (1e-4,1e-3,1e-2,3e-2,1e-1,3e-1,1): print('ridge',lam,'trained %.3f'%mean(score(h(a),b,lamf=lam) for a,b in pairs))
e=[mean(1 for _ in [0])]
torch.manual_seed(1); d=torch.minimum((p[:,None]-p)%P,(p-p[:,None])%P).float(); ev,V=torch.linalg.eigh(torch.exp(-d**2/2/16)); root=V@torch.diag(ev.clamp_min(0).sqrt())@V.T; sm=[root@torch.randn(P,D) for _ in range(6)]
for k in (('full',),('rank',2),('rank',4),('rank',8),('rank',16),('rank',32),('rot',)):
    print('map',k,'trained %.3f'%mean(score(h(a),b,kind=k) for a,b in pairs),'self %.3f'%mean(score(h(b),b,kind=k) for b in R),'smooth curve %.3f'%mean(score(X,b,kind=k) for X in sm for b in R))
print('LEAVE ONE OUT (own) different %.3f all %.3f smooth curve %.3f'%(mean(score(h(a),b,folds=59) for a,b in diff),mean(score(h(a),b,folds=59) for a,b in pairs),mean(score(X,b,folds=59) for X in sm for b in R)))
v=[]
for a,b in diff: 
    m=b['mu']*pow(a['mu'],-1,P)%P; v.append(hc.swap(a,b,min(m,P-m),folds=59))
print('LEAVE ONE OUT (author function) different %.3f'%mean(v))
sc={(a['mu'],a['seed'],b['mu'],b['seed']):score(h(a),b,folds=59) for a,b in pairs}
print('leave one out: mean gap between directions %.3f'%mean(abs(x-sc[k[2:]+k[:2]]) for k,x in sc.items()),'worse direction %.3f'%mean(min(x,sc[k[2:]+k[:2]]) for k,x in sc.items()))
# spectrum in native waves
for l in (0,1,2,3,5,8):
    s=torch.zeros(29)
    for z in R:
        X=nat(z,l); X=X-X.mean(0); f=torch.fft.rfft(X,dim=0).abs()**2; f=f.sum(1)[1:]; s+=f/f.sum()/12
    print('power by native wave after loop',l,[round(x,2) for x in s[:12].tolist()],'rest %.2f'%s[12:].sum())
print('receivers by donor seed equal start: %.3f other start %.3f'%(mean(score(h(a),b) for a,b in diff if a['seed']==b['seed']),mean(score(h(a),b) for a,b in diff if a['seed']!=b['seed'])))
print('sec',time.time()-t)
