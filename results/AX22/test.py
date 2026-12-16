"""Preflight without training: controls, balance, initial hashes."""
import json, torch
from experiments import ax22 as a, ax20
torch.set_num_threads(1)
base, pairs = a.old.inputs()
arms, _, _ = ax20.render(base, pairs)
ans = base['list']['ans'][48:]
x = (base['aligned']['st'][48:, 1:11] == a.h.VOCAB.index('b1')).long()
c = a.controls(ans, pairs, x.sum(1) % 2, base['aligned']['ops'][48:, 0].tolist(), x.sum(1).tolist())
print(json.dumps(c, indent=1))
