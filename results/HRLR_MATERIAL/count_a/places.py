"""Where the packages are: read from a scratch file, so that no private path enters the repository.
Usage: places.py LIST_OF_SITE_PACKAGES OUT.json (the copy with most .py files wins)"""
import os,sys,json
W='scipy networkx sklearn skimage sympy statsmodels astropy Bio rdkit brian2 neo desc simsopt librosa pyloudnorm propka pdb2pqr meeko mujoco'.split()
b={}
for d in open(sys.argv[1]).read().split('\n'):
    for w in W:
        q=os.path.join(d,w)
        if d and os.path.isdir(q):
            n=sum(f.endswith('.py') for _,_,fs in os.walk(q) for f in fs)
            if n>b.get(w,(0,))[0]: b[w]=(n,q)
json.dump(b,open(sys.argv[2],'w')); print({w:b.get(w,(0,))[0] for w in W})
