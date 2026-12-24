from swapx import *
torch.manual_seed(2); pairs=[(A,B) for A in R for B in R if A is not B]
def surrogate(X):
    m=X.mean(0); f=(torch.fft.rfft(X-m,dim=0).abs()**2).sum(1)[1:]; F=torch.arange(1,30)[:,None]*p*2*torch.pi/P
    a=(f/f.sum()).sqrt()[:,None]; return (torch.cos(F)*a).T@torch.randn(29,D)+(torch.sin(F)*a).T@torch.randn(29,D)
for l in (0,1,2,3,5,8):
    print('loop',l,'trained %.3f'%mean(score(nat(a,l),b) for a,b in pairs),'| hand-made with the same wave strengths, random directions %.3f'%mean(score(surrogate(nat(a,l)),b) for a,b in pairs for _ in range(2)),
      '| same, wrong renaming %.3f'%mean(score(surrogate(nat(a,l)),b,r=2) for a,b in pairs), '| trained, wrong renaming r=2 %.3f'%mean(score(nat(a,l),b,r=2) for a,b in pairs),flush=True)
