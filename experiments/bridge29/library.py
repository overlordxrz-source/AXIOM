"""Store the within-library cosines only. Reuse snapshot.py's archived layer and scaling."""
import json,sys
from pathlib import Path
import numpy as np
from sklearn.preprocessing import normalize

base=Path(sys.argv[1])
ix=json.loads((base/'review_night2/old_idx.json').read_text())
scale=np.load(base/'inner/i2_plain.npy',mmap_mode='r')[ix,4].astype(float).std(0)+1e-6
data=np.load('results/FARORDER/scores.npz')
def rows(name):
    x=np.load(base/name,mmap_mode='r')[data['at'],4].astype(float)
    return normalize((x-x.mean(0))/scale)
a=rows('inner5/i5_questions.npy')
b=rows('inner4/i3_plain.npy')
assert np.allclose(a@b.T,data['prior'],atol=1.e-12,rtol=0.)
with open('results/FOLLOWLINK/library.npy','xb') as f:
    np.save(f,b@b.T)
