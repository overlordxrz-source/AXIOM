# second method first: bell-curve guesses for all 48 cells
from common import *
import json
t0=time.time(); G={}
print('case  n m   K(normal method)')
for c in CASES:
    for m in(1,4):
        for n in(1,2,4,8):
            G[f'{c}{n}{m}']=Knorm(c,n,m,R=8000)
        print(c,'answers',m,[round(G[f'{c}{n}{m}'],0) for n in(1,2,4,8)],round(time.time()-t0,1),flush=True)
json.dump(G,open('norm.json','w'))
