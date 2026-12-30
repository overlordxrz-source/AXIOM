"""Recheck stored witnesses with integers only and add structural controls."""
import json
from pathlib import Path
from itertools import combinations
from data import extract
from solve import verify, fit, MODELS
from orders import Cover, merge

folder=Path(__file__).resolve().parents[2]/'results'/'LINKFORM'
for record,(tag,labels,table) in zip(map(json.loads,(folder/'replay.jsonl').read_text().splitlines()),extract(),strict=True):
    assert record['source']==tag and labels==record['labels']
    assert [r['model'] for r in record['fits']]==MODELS
    for result in record['fits']:
        assert verify(len(labels),table,result)
    print(tag,[(a['model'],a['twice_error']/2) for a in record['fits']],record['selected'])
for n in (3,4,17):
    t={(i,j):50+3*(i-j) for i in range(n) for j in range(n) if i!=j}
    good=fit(n,t,'reciprocal')
    assert good['twice_error']==0 and verify(n,t,good)
    assert Cover(n,t,0).minimum()==1
    t[0,1]=97
    bad=fit(n,t,'reciprocal')
    assert bad['twice_error']>=50 and verify(n,t,bad)
    for wrong in (good,dict(bad,lower=[]),dict(bad,theta=[0]*n,twice_error=0)):
        try:
            verify(n,t,wrong)
        except AssertionError:
            pass
        else:
            raise AssertionError('mutation accepted')
    print(n,'labels positive, reverse mismatch, 3 rejected certificate mutations')
# Three successive mandatory orders on distinct rows. No incompatible pair of rows.
t={(0,3):0,(0,4):100,(1,4):0,(1,5):100,(2,5):0,(2,3):100}
c=Cover(6,t)
assert all((1<<i | 1<<j) in c.order for i,j in combinations(range(6),2))
assert c.minimum()==2 and 7 not in c.order
print('no pairwise conflict, 3-row cycle requires 2 orders')
# Nonlinear response on true score differences, one symmetric monotone curve.
t={(i,j):50+(i-j)**3 for i in range(4) for j in range(4) if i!=j}
r=fit(4,t,'reciprocal')
assert verify(4,t,r) and r['twice_error']==0
print('PASS nonlinear calibration')
