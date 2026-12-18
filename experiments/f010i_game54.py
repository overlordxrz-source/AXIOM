"""F010i L4: full grid game at (5,4) with the committed solver, grids containing v0 = 1/5. python -m experiments.f010i_game54 OUT G..."""
import json, sys
from experiments.f010_adaptive import game
out = open(sys.argv[1], 'x')
for G in map(int, sys.argv[2:]): print(json.dumps(game(5, 4, G)), file=out, flush=True)
