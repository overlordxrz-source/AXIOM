"""Post hoc, after the score: why does broad fail on the exponential laws? Same episodes. (a) wider range, still two magnitudes; (b) three magnitudes on a coarse grid, range 1.8."""
import itertools, numpy as np
from experiments import h2_ceiling as H
L=H.new_laws(); g2=[round(.1*i,1) for i in range(21)]; g3=[0,.3,.6,.9,1.2,1.5,1.8]
WIDE=[[a]*k+[b]*(8-k) for a,b in itertools.combinations(g2,2) for k in range(1,8)]+[[a]*8 for a in g2]
TWO3=[[a]*k+[b]*(8-k) for a,b in itertools.combinations(g3,2) for k in range(1,8)]+[[a]*8 for a in g3]
THREE=TWO3+[[a]*i+[b]*j+[c]*(8-i-j) for a,b,c in itertools.combinations(g3,3) for i in range(1,7) for j in range(1,8-i)]
print('models',len(H.BROAD),len(WIDE),len(TWO3),len(THREE))
for n,(k,l) in enumerate(L.items()):
    if k[:3] not in('exp','nor'): continue
    d=H.generate(8801+n,l); z=d['z']; i=np.arange(len(z))
    def gain(m): s=z**2-2*z*m; a=H.choose(s); v=np.where(a<0,0.,d['truth'][i,a]); return v,(np.where(a<0,0.,s[i,a])-v).mean()
    fx=z**2-2*z*d['u']; a=H.choose(fx); f=np.where(a<0,0.,d['truth'][i,a]); sc=gain(H.scale_only(d,16))[0]; o=[]
    for nm,M in (('broad',H.BROAD),('wide',WIDE),('two coarse',TWO3),('three coarse',THREE)): v,gap=gain(H.mixture(d,M,(16,))[0]); w=H.stats(v-sc); o.append((nm,'over fixed %.3f, over scale %.3f [%.3f], promised-got %.3f'%((v-f).mean(),w['mean'],w['lower'],gap)))
    print(k,*o,sep='\n   ',flush=True)
