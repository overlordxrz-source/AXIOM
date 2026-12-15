from experiments import ax17_hrlr as old
import torch
import importlib.util
assert importlib.util.find_spec('experiments.ax19'), 'missing AX19 renderer'
from experiments import ax19 as new
torch.set_num_threads(1)
base, pairs = old.inputs()
changed, checks = new.render(base)
for name, source in [('shared-list','list'), ('scrambled','aligned')]:
    arm = changed[name]
    assert all(arm[k] is v for k,v in base[source].items() if k != 'st')
    assert torch.equal(arm['st'][:48],base[source]['st'][:48])
    assert arm['st'][48:].unique(dim=0).size(0) == 604
assert torch.equal(changed['shared-list']['st'][48:], base['list']['st'][48::4].repeat_interleave(4,0))
assert torch.equal(changed['scrambled']['st'][48:,1:11], base['aligned']['st'][48:,[4,9,2,7,10,1,8,5,3,6]])
print(checks)
assert new.gates(0,0,242,725,1027) == dict(P1=True,P2=False,P3=False,P4=True)
assert new.gates(0,604,241,725,1026) == dict(P1=False,P2=False,P3=True,P4=False)
assert new.gates(0,605,241,725,1026)['P2']
print('render and threshold tests passed')
