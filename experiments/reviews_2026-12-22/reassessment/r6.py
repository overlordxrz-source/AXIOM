import json, numpy as np
from math import comb
R=[json.loads(l) for l in open('/Users/overlord/Projects/AXIOM/results/ASSESS/c6.txt')]
rows=[(r['kind'],r['k'],np.array(r['binder']),np.array(r['scratch'])) for r in R]; al=np.concatenate([s/b for _,_,b,s in rows])
for k,n,b,s in rows: print(k,n,'scratch/binder',(s/b).round(2),'scratch examples',s*512,'binder',b*512)
print('ratio over all 21 runs: range',al.min().round(2),al.max().round(2),'share in [2,5]',np.mean((al>=2)&(al<=5)).round(2))
def rk(x): x=np.asarray(x,float); return np.array([(x<v).sum()+((x==v).sum()+1)/2 for v in x])
rho=lambda a,b: np.corrcoef(rk(a),rk(b))[0,1]
step=[n if k=='parity' else 1 for k,n,_,_ in rows]; size=[n for _,n,_,_ in rows]
for nm,c in (('scratch',[s.mean() for *_,s in rows]),('binder',[b.mean() for _,_,b,_ in rows])): print(nm,'mean steps',np.round(c),'Spearman with step %.2f, with size %.2f'%(rho(c,step),rho(c,size)))
p=[(n,s.mean()) for k,n,_,s in rows if k=='parity']; ks=[3,4,5,6]; print('parity cost ratio k=6 / k=2: observed',round(p[4][1]/p[0][1],1),' n^4 = 30^4 =',30**4,' C(30,6)/C(30,2) =',round(comb(30,6)/comb(30,2)))
x=[n for n,_ in p[1:]]; y=[np.log(c) for _,c in p[1:]]; print('growth per extra bit, k 3..6: factor %.2f (n would be 30)'%np.exp(np.polyfit(x,y,1)[0])); print('labels: 358400/45=%.0f 460800/45=%.0f 358400/31=%.0f 460800/31=%.0f binder/45: %.0f to %.0f'%(358400/45,460800/45,358400/31,460800/31,102400/45,435200/45))
