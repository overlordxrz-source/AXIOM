"""Pack only necessary scores from the cached local runs, no inference."""
from pathlib import Path
import numpy as np
import json, hashlib, sys
from sklearn.preprocessing import normalize
from match import z

base=Path(sys.argv[1])
review=base/'review_night2'
def load(path):
    print(path.name,hashlib.sha256(path.read_bytes()).hexdigest())
    return np.load(path,mmap_mode='r')
ix=json.loads((review/'old_idx.json').read_text())
old=load(base/'inner/i2_plain.npy')
q=load(base/'inner5/i5_questions.npy')
l=load(base/'inner4/i3_plain.npy')
group=(review/'five_eye.py').read_text().split("G='''")[1].split("'''")[0]
h=[t.split()[1] for t in group.splitlines()]
assert len(h)==48 and sum(s.count('L') for s in h)==110
r=Path('results/INNER4')
ids=[v['id'] for v in json.loads((r/'union.json').read_text())]
items=json.loads((r/'merged.json').read_text())['laws']
at=[ids.index(x['id']) for group in items for x in group['situations']]
assert [len(x['situations']) for x in items]==list(map(len,h))
m=[]
for k in (0,1,2,4):
    a,b=q[at,k].astype(float),l[at,k].astype(float)
    a-=a.mean(0); b-=b.mean(0)
    sd=np.vstack([a,b]).std(0)+1e-6
    m.append(z(normalize(a/sd)@normalize(b/sd).T))
scale=old[ix,4].astype(float).std(0)+1e-6
with open('results/FARORDER/scores.npz','xb') as f:
    np.savez_compressed(f,batch=np.stack(m,-1),prior=normalize(a/scale)@normalize(b/scale).T,
                        low=np.array(list(''.join(h)))=='L',at=at)
