import json, hashlib
from pathlib import Path
import numpy as np


def choose(s):
    return np.where(s.max(1)>0, s.argmax(1), -1)


def partition(a,b):
    return dict(same=a==b, context_skips=(a<0)&(b>=0), probe_skips=(b<0)&(a>=0),
                rank=(a>=0)&(b>=0)&(a!=b))


def evaluate(data,w):
    z,u,s,y = (data[k] for k in ('z','u','sigma','truth'))
    idx = np.arange(len(z))
    order = idx.copy()
    for level in np.unique(s):
        where = idx[s[:,0]==level]
        order[where] = np.roll(where,1)
    assert np.array_equal(s,s[order]) and (idx!=order).all() and np.array_equal(np.sort(order),idx)
    def context(v):
        return w[0]+w[1]*z**2+w[2]*s**2+w[3]*z*v
    p,q = context(u),z**2-2*z*u
    a,b = choose(p),choose(q)
    assert np.array_equal(a,data['context_action']) and np.array_equal(b,data['probe_action'])
    assert partition(a,choose(p))['same'].all()
    def gain(k):
        return np.where(k<0,0,y[idx,k])
    diff = gain(a)-gain(b)
    masks = partition(a,b)
    assert np.all(sum(masks.values())==1)
    groups = {k:[int(v.sum()),float(diff[v].sum()/len(z))] for k,v in masks.items()}
    assert abs(sum(v[1] for v in groups.values())-diff.mean())<1e-12
    return dict(mse=[float(((v-y)**2).mean()) for v in (p,q)],groups=groups,
                total=float(diff.mean()),aligned_minus_shift=float((gain(a)-gain(choose(context(u[order])))).mean()))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('requires assertions')
    root = Path('results/AX14_h2')
    w = json.loads((root/'summary.json').read_text())['coefficients']['context']
    out = {name:evaluate(np.load(root/(name+'.npz')),w) for name in ['heldA','heldB']}
    out['stamp'] = hashlib.sha256(Path('research/stamps/AX16/digicert.tsr').read_bytes()).hexdigest()
    print(json.dumps(out,indent=2))
