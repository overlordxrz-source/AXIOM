from core import *; import time; t=time.time()
rng=np.random.default_rng(1)
print('CALIBRATION, base'); 
for c in 'AC':
    m=true_m(rng,2_000_000,c,BASE); print(c,'true leads over nothing',np.round(100*(m.mean(0)-m[:,0].mean()),2),'nothing',round(100*float(m[:,0].mean()),2))
    print('  sd of true lead from kind to kind: package-nothing %.2f package-unpaired %.2f false-random %.2f'%tuple(100*(m[:,a]-m[:,b]).std() for a,b in((4,0),(4,5),(2,1))), ' share clipped %.5f'%((m<=.01)|(m>=.99)).mean())
def agree(par,n=2_000_000):
    q=ndtri(true_m(rng,n,'E',par)); D=par['rs']**.5*rng.standard_normal(n); T=par['rt']**.5*rng.standard_normal((n,2)); e=(1-par['rs']-par['rt'])**.5*rng.standard_normal((n,3))
    a=D+T[:,0]+e[:,0]<q[:,0]; b=D+T[:,0]+e[:,1]<q[:,0]; o=D+T[:,1]+e[:,2]<q[:,1]
    return (a==b).mean(),(a==o).mean()
for rs,rt in((.7,.1),(.7,0),(.7,.2),(.3,.1),(.5,.1),(.85,.1)):
    x=agree(BASE|dict(rs=rs,rt=rt),500000); print('rs %.2f rt %.2f: same text twice agrees %.3f, two arms agree %.3f'%(rs,rt,*x))
print('ALL LEADS 0 (4000 runs): each single comparison should beat 2.5%')
Z=(0,0,0,0,0)
for P,R,K in((1,1,30),(1,1,300),(4,1,100),(8,4,30)):
    v,b=simulate(11,4000,[K],P,R,Z); print(P,R,K,'beats % ',np.round(100*b[0],1),'mean %.2f'%(100*b.mean()),dict(zip(V,np.round(v[0],4))), 'sum',v[0].sum())
print('HUGE LEADS (package 40, far 40, unpaired 0):',[simulate(12,2000,[K],1,1,(40,40,0,0,40))[0][0].round(4).tolist() for K in (60,200)])
print('HUGE package only, unpaired equal -> open:',simulate(13,2000,[200],1,1,(40,0,40,0,40))[0][0].tolist())
print('SECOND METHOD: variance of kind-mean difference, sim vs integration (points sd); single power vs noncentral t; verdicts sim vs normal')
for c,P,R,K in(('A',1,1,600),('C',2,4,1000),('A',8,4,60),('D',8,4,40),('E',4,1,300),('F',1,4,800)):
    y=kinds(rng,int(1.5e6/P),P,R,c,BASE).astype(float); mu,S,W=cov_kind(P,R,c,BASE)
    f=lambda a,b:(100*(y[:,a]-y[:,b]).std(),100*(S[a,a]+S[b,b]-2*S[a,b])**.5)
    v,b=simulate(14,4000,[K],P,R,c); i,j=PAIRS[0] if c in'AD' else PAIRS[9] if c=='C' else PAIRS[10]; pi=PAIRS.index((i,j))
    sd=f(i,j)[1]/100; nc=(mu[i]-mu[j])*K**.5/sd; pw=stats.nct.sf(stats.t.ppf(.975,K-1),K-1,nc)
    print(c,P,R,K,'sd pk-n %.2f %.2f | pk-un %.2f %.2f'%(*f(4,0),*f(4,5)),'| power sim %.3f formula %.3f'%(b[0,pi],pw),'| sim',v[0].round(3),'normal',normal_verdicts(K,mu,S).round(3))
print('seconds',round(time.time()-t,1))
