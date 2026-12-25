from common import *
t0=time.time()
print('CONTROL 1: single comparisons, all leads 0 (spread 10 stays): share that beats, expect 0.025 each (one side)')
for n,m,K in((1,1,20),(1,1,300),(8,4,20),(8,4,100)):
    p,b=simbin([(0,0,0,0,0)],n,m,[K],6000,11); v=b[(0,0,0,0,0)][0]
    print(f' n{n} m{m} K{K}: mean {v.mean():.4f} min {v.min():.4f} max {v.max():.4f} (SE each {(.025*.975/6000)**.5:.4f}); verdicts',dict(zip(VERD,p[(0,0,0,0,0)][0].round(4))))
print('CONTROL 2: large leads -> always pass; package=unpaired large, far 0 -> open; near only -> stop')
for nm,c in(('package 40, unpaired 0',(40,0,0,0,40)),('package 40 = unpaired',(40,0,40,0,40)),('near 40 only',(0,0,0,0,40)),('near 0: stop must be rare',(0,0,0,0,0))):
    p,b=simbin([c],1,1,[2500],1000,12); print(' ',nm,dict(zip(VERD,p[c][0].round(4))))
print('CONTROL 3: true points and spread recovered from the right/wrong draws (case A)')
for D,T in((.6,.1),(.3,.1),(.8,.1),(.6,.3)):
    p,b,M=simbin(['A'],8,4,[1000],150,13,D=D,T=T,ret_means=True); M=M['A'].reshape(-1,8); q,S=kindcov('A',8,4,D=D,T=T)
    print(f' D{D} T{T} means x100',(M.mean(0)*100).round(2),'| max |cov sim - cov quadrature| x1e4',(abs(np.cov(M.T)-S).max()*1e4).round(2),'of diag',(S[0,0]*1e4).round(1))
    # spread: between-kind SD of true difference, from two halves is implied by quadrature n->inf
q,S=kindcov('A',10**9,1); d=S[CI,CI]+S[CJ,CJ]-2*S[CI,CJ]; print(' SD of true lead over kinds x100, all 11 comparisons:',(np.sqrt(d)*100).round(2))
print('time',round(time.time()-t0,1))
