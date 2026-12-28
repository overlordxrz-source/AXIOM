"""Preserve only the labels and decisions needed for BRIDGE29's exact replay."""
from pathlib import Path
import numpy as np
from hashlib import sha256
data={}
for m in ('null','lost','said','real'):
    for k in ('ratio','rest','digit','count'):
        prefix=f'{m}_{k}'
        p=Path('scratch/lost2/read')/(prefix+'.npz')
        print(prefix,sha256(p.read_bytes()).hexdigest())
        with np.load(p) as raw:
            for name in ('y','P','A'):
                x=raw[k+'/'+name]
                if name!='y':
                    x=x.argmax(-1)
                assert np.array_equal(x,x.astype(np.uint8)) and x.max()<10
                data[prefix+'/'+name]=x.astype(np.uint8)
with open('results/BRIDGE29/source/votes.npz','xb') as f:
    np.savez_compressed(f,**data)
