"""All four verdicts at the needed number in each changed world (normal theory, 40000 runs), highest false stop of C over all numbers, and the pilot formula"""
from core import *; import json
def dis(par,n=400000):
    rng=np.random.default_rng(4); q=ndtri(true_m(rng,n,'A',par)); rs,rt=par['rs'],par['rt']; re=(1-rs-rt)**.5
    D=rs**.5*rng.standard_normal(n); T=rt**.5*rng.standard_normal((n,2)); e=re*rng.standard_normal((n,3))
    a=D+T[:,0]+e[:,0]<q[:,0]; b=D+T[:,0]+e[:,1]<q[:,0]; o=D+T[:,1]+e[:,2]<q[:,4]; return (a!=o).mean(),(a!=b).mean()
top=[]
for i in range(14):
    s=json.load(open(f'sweep_{i}.json')); par=s['par']; do,ds=dis(par); print(f"{s['name']}  | two arms disagree {do:.3f}, same text twice {ds:.3f}")
    for P,R in((1,1),(8,4)):
        line=[]
        for j,c in enumerate(CASES):
            mu,S,_=cov_kind(P,R,c,par); K=int(s['K'][f'{P}x{R}'][j]); line.append(c+' '+'/'.join('%.1f'%(100*x) for x in normal_verdicts(K,mu,S,40000)))
            if c=='C':
                mx=max((normal_verdicts(int(k),mu,S,20000)[2],int(k)) for k in np.geomspace(max(12,.2*K),K,14)); top.append((mx[0],mx[1],i,P,R,K))
        t2=((S[4,4]+S[0,0]-2*S[4,0])); tau2=(cov_dev(par['kind'],par['tau'],par['rho'])[[4,0],[4,0]].sum()-2*cov_dev(par['kind'],par['tau'],par['rho'])[4,0]); v=do-(1-1/R)*ds
        print(f'   {P}x{R}: '+' | '.join(line)+f'  || C highest false stop {100*mx[0]:.1f}% at {mx[1]} kinds || sd {100*t2**.5:.1f}, formula {100*(tau2+(v-tau2)/P)**.5:.1f}',flush=True)
top.sort(reverse=True); print('checked with right/wrong answers, 6000 runs (pass/open/stop/undecided):')
for m,k,i,P,R,K in top[:2]+[t for t in top if t[2]==7]:
    par=json.load(open(f'sweep_{i}.json'))['par']; v,_=simulate(321,6000,[k,K],P,R,'C',par); print('variant',i,f'{P}x{R}',f'C at {k}:',(100*v[0]).round(1).tolist(),f'at {K}:',(100*v[1]).round(1).tolist(),flush=True)
