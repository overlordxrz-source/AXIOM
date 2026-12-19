# Design-time helper: list attribute names/shapes per family (does not read inst['_c']).
import numpy as np
from train_families import FAMILIES
for fid, F in FAMILIES.items():
    inst = F.gen(6, np.random.default_rng(0))
    print(fid, inst['sol_type'], inst['m'], [(k, np.shape(v)) for k, v in inst['attrs'].items()])
