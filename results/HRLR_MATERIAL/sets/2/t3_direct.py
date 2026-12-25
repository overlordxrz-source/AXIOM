"""Right/wrong simulation at the numbers the sweep (normal theory) gave for changed worlds; and false stops at SMALL numbers; and all six cases at common numbers"""
from core import *; import json,glob
print('A. sweep numbers checked with right/wrong answers, 4000 runs: wanted verdict should be about 80%')
KEY=[(1,1),(1,4),(4,1),(4,4),(8,4)]
for i in (1,3,5,4,7,9,10):
    s=json.load(open(f'sweep_{i}.json')); line=[]
    for P,R in((1,1),(1,4),(8,4)):
        for ci,c in((0,'A'),(2,'C'),(5,'F')):
            K=int(s['K'][f'{P}x{R}'][ci]); par=s['par']
            line.append(f"{P}x{R}{c}:{100*simulate(77+i,4000 if K<1500 else 2000,[min(K,3000)],P,R,c,par)[0][0][V.index(WANT[c])]:.1f}{'(at 3000)' if K>3000 else ''}")
    print(s['name'],' '.join(line),flush=True)
print('B. highest chance of a false stop at ANY number of kinds (20000 runs), percent')
for P,R in((1,1),(4,1),(8,4)):
    for c in 'ABCD':
        top=int(1.6*normal_K(P,R,c)); Ks=np.unique(np.geomspace(10,top,30).astype(int)); v,_=simulate(99,20000 if top<2000 else 6000,Ks,P,R,c); j=v[:,2].argmax()
        print(f'{P}x{R} {c}: {100*v[j,2]:.2f}% at {Ks[j]} kinds',end=' | ')
    print(flush=True)
