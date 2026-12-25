"""Why was world 2 up to 4 points lower at 8x4? Compare sd of the kind-mean difference and realised leads, then normal theory with world 2's own covariance. Then: all six cases at common numbers."""
from core import *
rng=np.random.default_rng(8)
def w2(case,n,P,R,clip=True):
    dev=rng.normal(0,.070711,(n,8)); m=.45+leads(case)+dev; ps=(m-.2)/.5
    sh=((ps<.01)|(ps>.99)).mean(); ps=np.clip(ps,.01,.99); typ=rng.random((n,P)); ch=rng.beta(3.5*ps[:,None,:],3.5*(1-ps[:,None,:]),(n,P,8))
    ch=np.where((typ<.2)[...,None],1.,np.where((typ>.7)[...,None],0.,ch)); return (rng.binomial(R,ch)/R).mean(1),sh
for c,K,P,R in(('A',54,8,4),('C',179,8,4),('F',87,8,4),('B',173,8,1),('E',192,4,1),('A',593,1,1)):
    y,sh=w2(c,400000,P,R); mu,S,_=cov_kind(P,R,c,BASE); mu0,S0,_=cov_kind(P,R,c,BASE|dict(su=0.)); C=np.cov(y.T); sd=lambda S:100*(S[4,4]+S[0,0]-2*S[4,0])**.5
    print(c,f'{P}x{R}',K,'sd package-nothing: world 2 %.2f, base %.2f, base without kind difficulty %.2f'%(sd(C),sd(S),sd(S0)),'| realised leads',np.round(100*(y.mean(0)-y[:,0].mean()),2)[3:],'clipped %.4f'%sh,
      '| wanted % by normal theory: world 2 %.1f, base %.1f'.replace('% by','pct by')%tuple(100*normal_verdicts(K,a,b,40000)[V.index(WANT[c])] for a,b in((y.mean(0),C),(mu,S))),flush=True)
print('ALL SIX CASES AT ONE NUMBER OF KINDS (right/wrong, 6000 runs): pass/open/stop/undecided in %')
for P,R,Kl in((1,1,(600,1100,2000)),(4,1,(170,300,560)),(8,4,(55,100,180))):
    for K in Kl: print(f'{P}x{R} {K} kinds: ',' '.join(c+' '+'/'.join('%.1f'%(100*x) for x in simulate(5,6000 if K<1000 else 3000,[K],P,R,c)[0][0]) for c in CASES),flush=True)
