import json, sys, torch
from experiments import ax24 as a
torch.set_num_threads(1); torch.use_deterministic_algorithms(True)
arch = sys.argv[1]
for c in 'IA':
    r, _ = a.train(arch, c, 9401, 12000)
    print(json.dumps(r), flush=True)
