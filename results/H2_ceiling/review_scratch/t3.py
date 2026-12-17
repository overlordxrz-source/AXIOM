import sys,numpy as np; from rev import *; from experiments.h2_ceiling import new_laws
import collections; F=[];C=collections.Counter()
for i,(k,l) in enumerate(new_laws().items()):
    d=generate(8801+i,l); A=lambda mu:act(d['z'],d['beta'],mu); W=dict(np.load(sys.argv[1]+f'/W_new_{k}.npz')); V=dict(np.load(sys.argv[1]+f'/V_{k}.npz')); b=W['broad']; s=W['scale']
    X=dict(sp=A(spikegrid(d,16)),sg=A(spikegrid(d,16,'gauss'))); g=W['grid']
    simple=max(0,V['fixed'].mean(),V['agree'].mean(),V['scale0'].mean()); 
    C['mem']+=win(b-V['broad0']); C['scale mem']+=win(s-V['scale0']); C['grid>scale',k[:3]]+=win(g-s); C['broad>grid',k[:3]]+=win(b-g); C['grid>broad',k[:3]]+=win(g-b); C['sp>=broad',k[:3]]+=win(b-X['sp']); C['b>sg',k[:3]]+=win(b-X['sg'])
    nowrap=st((b-s)[64:]); print(f'{k:8s} spike2num-over-fixed {(X["sp"]-W["fixed"]).mean():+.3f} gauss-slab {(X["sg"]-W["fixed"]).mean():+.3f} broad {(b-W["fixed"]).mean():+.3f} | broad-spike2 %+.3f [%+.3f] | broad-gslab %+.3f [%+.3f] | broad16-broad0 %+.3f [%+.3f] scale16-scale0 %+.3f [%+.3f]'%(*st(b-X['sp']),*st(b-X['sg']),*st(b-V['broad0']),*st(s-V['scale0'])),'told-best of none/fixed/agree/scale0 %.3f'%(V['told'].mean()-simple),'nowrap %.3f [%.3f]'%nowrap)
print(dict(C))
# leak test
l=new_laws()['sparse1']; d=generate(8814,l); e={k:v.copy() for k,v in d.items()}; e['beta'][:]=0; e['truth'][:]=0
import experiments.h2_ceiling as H
for n,f in (('broad16',lambda d:H.mixture(d,H.BROAD[::40],(16,))[0]),('scale16',lambda d:H.scale_only(d,16))):
    a=f(d); print(n,'changes when truth is zeroed:',abs(a-f(e)).max()); q={k:v.copy() for k,v in d.items()}; q['z'][2000]*=1.7; ch=np.flatnonzero((f(q)!=a).any(1)); print('  episodes moved by editing z of 2000:',ch.min(),ch.max(),len(ch))
