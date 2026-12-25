# sensitivity, all 48 cells, second method (agrees with right/wrong runs, see t3 outputs; variants re-checked with right/wrong answers in t5)
from common import *
from common import _gx,_gw
import json,sys
J=lambda s: effcov()+np.ones((8,8))*(s/100)**2
ctrl0=effcov('rho0.5').copy(); ctrl0[RA,:]=ctrl0[:,RA]=0; ctrl0[FA,:]=ctrl0[:,FA]=0
VAR={'base':{}, 'difficulty not shared (D0)':dict(D=0.), 'difficulty weak (D.3)':dict(D=.3),'difficulty strong (D.8)':dict(D=.8),
'text fit none (T0)':dict(T=0.),'text fit strong (T.3)':dict(T=.3),
'spread 5':dict(cov=effcov('base',5)),'spread 20':dict(cov=effcov('base',20)),
'leads independent (rho0; text-text SD 14)':dict(cov=effcov('rho0')),'leads together (rho.9; text-text SD 4.5)':dict(cov=effcov('rho0.9')),
'relative-type arms together, controls apart':dict(cov=effcov('related')),'controls equal in every kind':dict(cov=ctrl0),
'kinds differ in difficulty, SD 15':dict(cov=J(15)),
'favourable (D.8,T0,spread5)':dict(D=.8,T=0.,cov=effcov('base',5)),'unfavourable (D.3,T.3,spread20)':dict(D=.3,T=.3,cov=effcov('base',20))}
part=int(sys.argv[1]); t0=time.time(); out={}
for v in list(VAR)[part::3]:
    k=VAR[v]; D,T=k.get('D',.6),k.get('T',.1)
    b=ndtr((ndtri(.45)+np.sqrt(D)*_gx)/np.sqrt(1-D)); cross_=1-2*(.45-(b*b)@_gw); b2=ndtr((ndtri(.45)+np.sqrt(D+T)*_gx)/np.sqrt(1-D-T)); same=1-2*(.45-(b2*b2)@_gw)
    print(f'## {v}: same problem gets same mark in two arms {cross_:.2f}, asked twice in one arm {same:.2f}')
    for m in(1,4):
        for c in CASES:
            r=[Knorm(c,n,m,R=6000,Kcap=12000,**k) for n in(1,2,4,8)]; out[f'{v}|{c}|{m}']=r
            print(f'  {c} answers {m}: '+' '.join('over12000' if x>12000 else f'{x:.0f}'+('*' if x>3000 else '') for x in r),flush=True)
print('* = over 3000. time',round(time.time()-t0)); json.dump(out,open(f'sens_{part}.json','w'))
