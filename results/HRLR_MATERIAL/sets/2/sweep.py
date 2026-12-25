"""How the needed number moves. Normal-theory method (checked against the right/wrong simulation in all 48 cells). argv: from to (variant numbers)"""
import sys,json; from core import *
VAR=[('base',{}),('difficulty shared weakly rs .3',dict(rs=.3)),('difficulty shared rs .5',dict(rs=.5)),('difficulty shared strongly rs .85',dict(rs=.85)),
('text suits single problems: not at all rt 0',dict(rt=0.)),('text suits single problems: strongly rt .25',dict(rt=.25)),
('text arms move together rho .5',dict(kind='together',rho=.5)),('text arms move together rho .9',dict(kind='together',rho=.9)),
('leads over nothing independent, sd 10 each',dict(kind='overnothing')),
('spread 5',dict(tau=5.)),('spread 20',dict(tau=20.)),('kinds equally hard su 0',dict(su=0.)),('kinds differ more in difficulty su 20',dict(su=.2)),
('spread 0',dict(tau=0.01))]
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,min(b,len(VAR))):
    n,ch=VAR[i]; par=BASE|ch; out={}
    print(f'{n:52s}',end='')
    for P,R in((1,1),(1,4),(4,1),(4,4),(8,4)):
        k=[normal_K(P,R,c,par) for c in CASES]; out[f'{P}x{R}']=k; print(f' {P}x{R}:'+'/'.join('%.0f'%x for x in k),end='')
    print(flush=True); json.dump(dict(name=n,par=par,K=out),open(f'sweep_{i}.json','w'))
