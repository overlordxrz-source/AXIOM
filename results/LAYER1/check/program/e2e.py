"""the program's own run(), end to end, in the copy: names as stand-in texts, made-up states"""
from worlds import *; out=B+'e2e/'; os.makedirs(out,exist_ok=True)
for nm,kw in(('yes',dict(s=.8)),('plain0',{})): np.save(out+'layer1.npy',states(nm,5,7,**kw)); print('=====',nm,kw,flush=True); L.run(out,3)
