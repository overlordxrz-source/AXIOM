import numpy as np, os
from own import *
O='/private/tmp/claude-501/s/723110316957/scratchpad/review_inner1/'
z=lambda X:(X-X.mean(0))/(X.std(0)+1e-9); B=np.load(I+'bare.npy',mmap_mode='r'); sh=lambda t:f'{t[0]}-{t[1]} p {t[2]:.4f}'
for name,p in(('registered',I+'bare_mixed.npy'),('seed 1',O+'bare_mixed_s1.npy'),('seed 2',O+'bare_mixed_s2.npy')):
    if not os.path.exists(p): continue
    X=np.load(p,mmap_mode='r')
    for w,f in(('plain cosine',lambda a:a),('divided',z)):
        o=[]
        for l in(39,40,41,42,43): b=place(cos(f(np.array(B[:,l],dtype=float))))<=5; m=place(cos(f(np.array(X[:,l],dtype=float))))<=5; o.append(f'{l}: {int(b[decs].sum())}/{int(m[decs].sum())} {sh(links_test(b,m))}')
        print(name,w,' | '.join(o))
