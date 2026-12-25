# T1 as the text states it: arms solved per problem, unit of the interval = kind of structure (text: "intervals over kinds").
# Model (mine): each kind has its own lead of the far relative (mean lead, spread sd between kinds); rivals 45%, near +7;
# within a problem the arms share a difficulty (normal, correlation chosen so that ~30% of problems disagree).
import numpy as np
from math import sqrt
from scipy.stats import norm,t
rng=np.random.default_rng(1225)
S=1500; rho=.68
def run(K,m,lead,sd,bare=None):
    # arms: 0 far+dict 1 nothing 2 random 3 false 4 near 5 far bare 6 dictionary alone
    d=rng.normal(0,sd,(S,K)) if sd else np.zeros((S,K))
    q=[.45+lead+d]+[np.full((S,K),.45)]*3+[np.full((S,K),.52)]+[.45+(lead if bare is None else bare)+d]+[.45+lead+d]
    sh=rng.standard_normal((S,K,m))*sqrt(rho)
    y=[(sh+rng.standard_normal((S,K,m))*sqrt(1-rho)<norm.ppf(np.clip(p,.01,.99))[...,None]).mean(2) for p in q]
    c=t.ppf(.975,K-1)/sqrt(K)
    def iv(a,b): z=y[a]-y[b]; M=z.mean(1); H=c*z.std(1,ddof=1); return M-H,M+H
    lo=np.array([iv(0,j)[0] for j in(1,2,3)]); hi=np.array([iv(0,j)[1] for j in(1,2,3)])
    ps=(lo>0).all(0); near=iv(4,2)[0]>0; low=(hi.min(0)<.05); low5=np.array([iv(5,j)[1] for j in(1,2,3)]).min(0)<.05
    low6=np.array([iv(6,j)[1] for j in(1,2,3)]).min(0)<.05
    s1=~ps&near&low; s2=s1&low5; s3=s2&low6
    return ps.mean(),s1.mean(),s2.mean(),s3.mean(),near.mean()
sh=rng.standard_normal(400000)*sqrt(rho);a=[sh+rng.standard_normal(400000)*sqrt(1-rho)<norm.ppf(.45) for _ in'ab'];print('share of problems where two equal arms disagree %.2f'%(a[0]!=a[1]).mean())
print('columns: pass | stop as written (bundle only) | stop, both far arms must end below 5 | stop, also the dictionary alone | near relative seen')
for K,m,sd in((20,47,0),(20,47,.10),(20,47,.05),(60,16,.10),(120,8,.10),(240,4,.10)):
    for lead in(0,.05,.10):
        print(f'{K:3d} kinds x {m:2d} problems, spread {100*sd:2.0f}, true lead {100*lead:3.0f}: '+' | '.join('%.2f'%v for v in run(K,m,lead,sd)))
print("Astra's case: bundle useless, far relative alone truly gains 14 points; 240 kinds x 4, spread 10")
print('   '+' | '.join('%.2f'%v for v in run(240,4,0,.10,.14)))
