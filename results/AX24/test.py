"""Preflight controls and timing on random labels. No registered training."""
import json, time, torch
from experiments import ax24 as a
torch.set_num_threads(1)
print(json.dumps(a.preflight(), indent=1)); print('runs per architecture', len(a.grid()))
for k, c in a.MODELS.items():
    m = c(); z = torch.randint(2, (64, 15)); o = torch.randint(2, (64,)); t = time.time()
    for _ in range(200):
        m(z, o).sum().backward()
    print(k, 'ms per step', (time.time()-t)*5)
