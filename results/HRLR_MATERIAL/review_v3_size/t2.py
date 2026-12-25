# T2. E=(address-chance)-.8(reading-chance). Per kind K, m questions that hold the true one (4/5 of all). Latent normal: shared question difficulty (.5), kind effect per instrument.
# chance taken as known. K kinds, interval over kinds.
import numpy as np
from math import sqrt
from scipy.stats import norm,t
rng=np.random.default_rng(36)
def f(K,m,a,r,c,sk=.10,S=2500):
    z=lambda *s:rng.standard_normal(s,dtype=np.float32); d=z(S,K,m)*sqrt(.5)
    y=[(d+z(S,K,m)*sqrt(.5)<norm.ppf(np.clip(p+z(S,K)*sk,.005,.995))[...,None]).mean(2) for p in(a,r)]
    A,R=y[0]-c,y[1]-c; E=A-.8*R; h=t.ppf(.975,K-1)/sqrt(K)
    rd=R.mean(1)-h*R.std(1,ddof=1)>0; e=E.mean(1); w=h*E.std(1,ddof=1); return (rd&(e+w<0)).mean(),(rd&(e-w>0)).mean(),(~rd).mean()
print('kinds x questions (all questions, a fifth of them without a true one): pass | stop | no verdict; chance .07 (first 10 of 150)')
for r in(.17,.27,.47,.81):
    for q,n in((.4,'address reaches .4 of reading'),(.6,'.6'),(1.0,'1.0'),(1.1,'1.1')):
        a=.07+q*(r-.07)
        if a<.97: print(f'  reading {r:.2f}, {n}: '+' ; '.join(f'{K} kinds x {m} ({int(K*m*1.25)}) %.2f | %.2f | %.2f'%f(K,m,a,r,.07) for K,m in((40,4),(60,8),(120,8),(200,8),(400,8))),flush=True)
print('published values (CPR): address .26 reading .81:',' ; '.join(f'{K}x{m} %.2f | %.2f | %.2f'%f(K,m,.26,.81,.07) for K,m in((20,4),(40,4))),' imagined answer .44:',' ; '.join(f'{K}x{m} %.2f | %.2f | %.2f'%f(K,m,.44,.81,.07) for K,m in((20,4),(40,4),(60,8))))
