# do right/wrong answers give 80% where the bell-curve method says so? and does another shape of the world change it?
from common import *
import json,sys
S={}; [S.update(json.load(open(f'sens_{p}.json'))) for p in(0,1,2)]
M={}; [M.update(json.load(open(f'main_{n}_{m}.json'))) for n in(1,2,4,8) for m in(1,4)]
src=open('t4_sens.py').read(); ns=dict(globals()); exec(src[src.index('J='):src.index('part=')],ns); VAR=ns['VAR']
t0=time.time(); mode=sys.argv[1]; ncol={1:0,2:1,4:2,8:3}
if mode=='var':
    print('share with the wanted verdict in the right/wrong simulation (4000 runs, SE .006) at the number of kinds the bell-curve method gave; expect .80'); al=[]
    for i,v in enumerate(VAR):
        if v=='base': continue
        k=VAR[v]; line=[]
        for c in 'ACE':
            for n,m in((1,1),(8,4)):
                K=S[f'{v}|{c}|{m}'][ncol[n]]
                if K>3000: line.append(f'{c}{n}/{m} K{K:.0f} not run'); continue
                p,_=simbin([c],n,m,[round(K)],4000,[5,i,n,ord(c)],**k); x=p[c][0][VERD.index(WANT[c])]; al.append(x); line.append(f'{c}{n}/{m} K{K:.0f} {x:.3f}')
        print(f'{v}: '+' | '.join(line)+f' [{time.time()-t0:.0f}s]',flush=True)
    print('all:',len(al),'cells, mean',np.mean(al).round(4),'min',min(al),'max',max(al))
if mode=='shape':
    def simfix(c,n,m,K,R,seed,f=.414,g=.138):
        """built separately: a share f of problems is simply solved or not whatever the text, a share g of the other problem-text pairs is frozen, the rest are coin throws"""
        rng=np.random.default_rng(seed); cnt=np.zeros(4); done=0; b=max(1,int(8e6/(K*n*8))); tc=tdist.ppf(.975,K-1)
        while done<R:
            r=min(b,R-done); q=.45+leads(c)+rng.normal(0,.1/2**.5,(r,K,8)); qq=np.clip(.45+(q-.45)/(1-f),0,1)[:,:,None,:]
            fixed=rng.random((r,K,n,1))<f; val=rng.random((r,K,n,1))<.45
            froz=rng.random((r,K,n,8))<g; fv=rng.random((r,K,n,8))<qq; dr=rng.binomial(m,np.broadcast_to(qq,(r,K,n,8)))
            X=np.where(fixed,val*m,np.where(froz,fv*m,dr)).mean(2)/m
            d=X[...,CI]-X[...,CJ]; mu=d.mean(1); h=tc*d.std(1,ddof=1)/K**.5
            vd,_=verdict(mu,mu-h,mu+h,X[...,:3].mean(1)); cnt+=np.bincount(vd,minlength=4); done+=r
        return cnt/R
    print('at the main answer K (4000 runs): wanted verdict, all four verdicts')
    for c in CASES:
        for n,m in((1,1),(8,4)):
            K=M[f'{c}{n}{m}']['K']; a=simfix(c,n,m,K,4000,[6,n,ord(c)]); b=simbin([c],n,m,[K],4000,[7,n,ord(c)],skew=True)[0][c][0]
            print(f'{c} n{n} m{m} K{K}: fixed-or-coin problems {a[VERD.index(WANT[c])]:.3f} {a.round(3)} | lopsided leads (1 kind in 5 far above) {b[VERD.index(WANT[c])]:.3f} {b.round(3)} [{time.time()-t0:.0f}s]',flush=True)
if mode=='single':
    from scipy.stats import nct
    print('single comparison power, formula (noncentral t) against right/wrong simulation, 20000 runs')
    for c,n,m,K,q in(('A',1,1,300,9),('A',8,4,40,9),('B',2,1,400,9),('E',4,4,30,10),('A',1,4,60,0)):
        mu,Sg=kindcov(c,n,m); i,j=CI[q],CJ[q]; sd=(Sg[i,i]+Sg[j,j]-2*Sg[i,j])**.5; dl=(mu[i]-mu[j])/sd*K**.5
        f=1-nct.cdf(tdist.ppf(.975,K-1),K-1,dl); s=simbin([c],n,m,[K],20000,[8,n,m,K])[1][c][0][q]
        print(f' {c} n{n} m{m} K{K} {ARMS[i]}-{ARMS[j]}: SD over kinds {sd*100:.1f} points; formula {f:.4f} simulation {s:.4f} (SE {(f*(1-f)/20000)**.5:.4f})')
