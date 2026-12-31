"""Which needed facts are named in the statement itself? Rebuilds the X18 record from a fresh local extraction (raw.tmp, deleted afterwards), checks it equals record.npz, keeps numbers only."""
from lib import *
import runpy,sys,pathlib
H=pathlib.Path(__file__).parent; sys.argv=["build",str(H/"raw.tmp"),str(H/"rebuilt.tmp.npz")]; g=runpy.run_path(str(ROOT/"experiments/X18/build.py"))
r=np.load(H/"rebuilt.tmp.npz"); print("same record:",{k:bool(r[k].shape==z[k].shape and (r[k]==z[k]).all()) for k in z})
pos,sy,P,need=g["pos"],g["sy"],g["P"],g["need"]; T=g["T"]
s2f=np.full(len(sy),-1); intern=0
for a,i in sy.items():
    if a in pos: s2f[i]=pos[a]
    elif a in T: intern+=1
print("statement symbols that are recorded theorems:",(s2f>=0).sum(),"; other theorems (helpers and outside the fields):",intern)
rows=[]
for i,x in enumerate(P):
    o=set()
    for c in (y.rsplit('*',1)[0] for y in x[6].split(',') if y):
        if c in pos: o.add(pos[c])
        elif c in T and T[c][4]=='true': o|={pos[q] for q in need(c)if q in pos}
    rows+=[(i,f) for f in o if f<i]
np.savez_compressed(H/"visible.npz",vis=np.array(rows,np.int32),s2f=s2f,thm=np.array([a in T for a in sy]))
