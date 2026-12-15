import torch
from experiments import ax20 as a
torch.set_num_threads(1)
x = torch.tensor([[1]+[0]*9, [1,1]+[0]*8, [2]+[0]*9])
assert a.T(x).tolist() == [[0]+[1]*9, x[1].tolist(), x[2].tolist()]
assert all(a.gates(725,0,2054,604).values())
assert not any(a.gates(2053,1329,2053,603).values())
base, pairs = a.old.inputs()
arms, ix, stats = a.render(base, pairs)
assert ix.unique().numel() == 2416 and stats['distinct'] == 604
assert torch.equal(arms['C']['ans'][ix+48], base['aligned']['ans'][48:])
print(stats)
