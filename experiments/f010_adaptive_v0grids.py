"""Follow-up to f010_adaptive.py: grids that contain v0 (reviewer's finding, 2026-12-17). Uses the committed solver unchanged."""
import json, sys
from experiments.f010_adaptive import game
out = []
for n, K, Gs in ((3, 2, (5, 10, 15)), (4, 2, (13,)), (4, 3, (5, 15))):
    for G in Gs: r = game(n, K, G); out.append(r); print(json.dumps(r), flush=True)
json.dump(out, open(sys.argv[1], 'x'), indent=1)
