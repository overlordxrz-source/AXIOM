import numpy as np
for c in ('equal_words','full_words','full_pair','wide_words','wide_pair'):
    B={}
    for l in open(f'out/{c}_random.txt'): x=l.split(); B.setdefault(x[4],[]).append((int(x[5].split(',')[0]),*map(float,x[6:])))
    f,e=np.array(B['fresh']),np.array(B['everything']); d=f[:,0]==0; z=f[:,2]>50
    print(c,'dead ends first:',(d&z).sum(),'lives, everything/fresh at kind 2',round(e[d&z,2].mean()/f[d&z,2].mean(),2),'| another kind first (second not dead ends):',round(e[~d&z,2].mean()/f[~d&z,2].mean(),2))
    p,h,w=np.array(B['parts'])[:,1:],f[:,1:],np.array(B['whole'])[:,1:]
