"""exact two-number rule: size b and number k of filled slots, rest empty (106 laws), same 17 episodes. sparse laws, original then 20 fresh seeds; leak control with full BROAD"""
import sys,numpy as np; from rev import *; import rev; from experiments.h2_ceiling import new_laws; import experiments.h2_ceiling as H
def count_rule(d,m=16):
    keep=rev.itertools.combinations
    class It:  # only pairs (0,b)
        @staticmethod
        def combinations(l,r): return [(0.0,b) for b in l if b>0]
    rev.itertools=It
    try: return broad(d,(m,))[m]
    finally: rev.itertools=itertools
import itertools
N=[0,0,0];tot=[]
for s in [None]+list(range(20)):
    for i,(k,l) in enumerate((new_laws() if s is None else new_laws(770100+s)).items()):
        if k[:3]!='spa' and s is not None: continue
        d=generate(8801+i if s is None else 7702000+100*s+i,l); A=lambda mu:act(d['z'],d['beta'],mu); c=A(count_rule(d)); sc=A(scale(d,16)); f=A(d['u']); b=A(broad(d,(16,))[16])
        if s is None: print(k,'count rule over fixed %+.3f, broad over it %+.3f [%+.3f]'%((c-f).mean(),*st(b-c)),'it over scale %+.3f [%+.3f]'%st(c-sc))
        else: N[0]+=win(b-c); N[1]+=win(c-sc); N[2]+=win(b-sc); tot.append([(x-f).mean() for x in (b,c,sc)])
print('fresh sparse laws',len(tot),'broad beats count',N[0],'count beats scale',N[1],'broad beats scale',N[2],'mean over fixed broad,count,scale',np.mean(tot,0))
d=generate(8814,new_laws()['sparse1']); a=H.mixture(d,H.BROAD,(16,))[0]; q={k:v.copy() for k,v in d.items()}; q['z'][2000]*=1.7; x=H.mixture(q,H.BROAD,(16,))[0]; ch=np.flatnonzero((a!=x).any(1)); e={k:v.copy() for k,v in d.items()}; e['beta'][:]=0;e['truth'][:]=0
print('leak: truth zeroed',abs(H.mixture(e,H.BROAD,(16,))[0]-a).max(),'moved by edit of 2000:',ch.min(),ch.max(),len(ch))
