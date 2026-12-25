# T3 finding, repaired reading: the left-out fields are taken as they are (verdict holds for these fields), interval over kinds and starts together.
# "true lead" = lead averaged over these fields. Variances: kinds sk^2/K, questions dis/N, starts 2ss^2/(trainings). Satterthwaite degrees of freedom.
import numpy as np
from math import sqrt
from scipy.stats import t
rng=np.random.default_rng(35); S=20000
def go(mu,tr,K,m,ss,sk,dis,R,F,turn):
    J=len(mu); tr=np.array(tr); n=R*F if turn else R; N=K*m
    vk=(sk*sk/2/K+dis/2/N); X=np.array(mu)+rng.standard_normal((S,J))*sqrt(vk)+tr*rng.standard_normal((S,J))*ss/sqrt(n)
    dfs=(R-1)*F if turn else R-1
    vs=tr*ss*ss/n*rng.chisquare(dfs,(S,J))/dfs; vq=vk*rng.chisquare(K-1,(S,J))/(K-1)
    def iv(a,b):
        A,B,C,D=vs[:,a],vs[:,b],vq[:,a],vq[:,b]; v=A+B+C+D; df=v*v/((A*A+B*B)/dfs+(C*C+D*D)/(K-1)); h=t.ppf(.975,df)*np.sqrt(v); d=X[:,a]-X[:,b]; return d-h,d+h
    up=lambda i:i[0]>0; low=lambda i:i[1]<.05
    r=[iv(0,j) for j in range(1,6)]; P=np.all([up(i) for i in r],0); p0,pa=iv(6,1),iv(6,0)
    S1=up(p0)&up(pa)&~up(r[0])&low(r[0]); S2=up(r[0])&~up(r[1])&low(r[1]); S3=up(r[0])&np.any([~up(i)&low(i) for i in r[2:]],0)
    return P.mean(),((S1|S2|S3)&~P).mean(),up(r[0]).mean()
T=[1,1,1,0,0,0,1]
print('control: one comparison, no lead, passes:',' '.join('%.3f'%go([0]*7,T,120,8,ss,.10,.30,5,8,tn)[2] for ss in(.03,.15) for tn in(True,False)))
for tn,name in((True,'every field in turn (8 fields x 5 starts)'),(False,'one split (5 trainings)')):
    for ss in(.03,.15):
        for K,m in((120,8),(200,8),(300,8),(120,16)):
            p=[go([L,0,0,0,0,0,L+.15],T,K,m,ss,.10,.30,5,8,tn)[0] for L in(.05,.07,.10,.15)]
            s=[go(mu,T,K,m,ss,.10,.30,5,8,tn)[1] for mu in([0]*6+[.2],[.15,0,.15,0,0,0,.25],[.15,0,0,0,0,.15,.25])]
            print(f'{name}, starts {100*ss:2.0f}, {K} kinds x {m}: five rivals beaten at lead 5 | 7 | 10 | 15: '+' | '.join('%.2f'%x for x in p)+' || stop when useless / any training / learning unnecessary: '+' / '.join('%.2f'%x for x in s),flush=True)
