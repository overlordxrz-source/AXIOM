"""Unknowns moved together: kindest and harshest corner (normal theory)"""
from core import *
for n,ch in(('kind: rs .85 rt .05 spread 5',dict(rs=.85,rt=.05,tau=5.)),('harsh: rs .3 rt .25 spread 20',dict(rs=.3,rt=.25,tau=20.))):
    print(n,' '.join(f'{P}x{R}:'+'/'.join('%.0f'%normal_K(P,R,c,BASE|ch) for c in CASES) for P,R in((1,1),(1,4),(4,1),(4,4),(8,4))))
