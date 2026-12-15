import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import json, hashlib
from pathlib import Path
import numpy as np
p=Path(__file__).parent/'run'
r=json.loads((p/'summary.json').read_text())
for f,h in r['sha256'].items():
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
assert len(r['fit']['grid'])==21 and all(len(g)==21 for g in r['fit']['calibration'].values())
for name,h in r['held'].items():
    d=dict(np.load(p/(name+'.npz')))
    g=(d['z']-d['beta'])**2-d['beta']**2
    for k in h['summary']:
        a=d[k+'_action']
        x=np.array([0 if j==-1 else row[j] for row,j in zip(g,a)])
        np.testing.assert_allclose(x,d[k+'_gain'],atol=1e-12,rtol=0)
        assert abs(x.mean()-h['summary'][k]['mean'])<1e-12
    for key,v in h['paired'].items():
        a,b=key.split('-')
        y=d[a+'_gain']-d[b+'_gain']
        assert abs(y.mean()-v['mean'])<1e-12
        assert abs(y.mean()-1.96*y.std(ddof=1)/64-v['lower'])<1e-12
    print(name,len(h['paired']),'paired comparisons checked')
    for k in ['rank','util']:
        i=d[k+'_zero_score'].argmax(1); j=d['est_zero_score'].argmax(1)
        print(k,'changed forced choices',int((i!=j).sum()),'forced delta',float((g[np.arange(4096),i]-g[np.arange(4096),j]).mean()))
