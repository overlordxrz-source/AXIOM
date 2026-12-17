"""AX25: separate leap from total influence and threshold form (AX24 review, Attack 3).
Reuses AX24's frozen task, models, data, training and structure code unchanged; only adds mixers h."""
import json
from pathlib import Path
import signal
import subprocess
import sys

import numpy as np
import torch

from experiments import ax24 as B
from experiments.h3e2_fit import check, sha

DESIGN = json.loads(Path('results/AX25/design/candidates.json').read_text())
NEW = {k: v['h'] for k, v in DESIGN['cells'].items()}          # P1 P2 Q1 R1 R2


def table(h):
    hv = np.array([h >> i & 1 for i in range(16)], dtype=np.int8)
    return lambda b, c, d, e: hv[np.asarray(b)+2*np.asarray(c)+4*np.asarray(d)+8*np.asarray(e)]


for k, h in NEW.items():
    B.CELLS[k] = table(h)                       # in place: B.encode and B.structure read this dict
CELLS = ('C', 'D', 'G', *NEW)
TWINS = ('D', 'P1')
SEEDS = B.SEEDS


def preflight():
    out = dict(budget=B.budget(), structure={c: B.structure(c) for c in CELLS})
    for c in CELLS:                             # AX24 structure code agrees with the design enumeration
        d = DESIGN['anchors'].get(c) or DESIGN['cells'][c]
        s = out['structure'][c]
        check((s['depends'], s['leap'], s['first_order'], s['first_coefficient']) ==
              (d['depends'], d['leap'], d['first_order'], d['first_coefficient']), 'structure '+c)
    cube = B.bits(np.arange(2**B.E))
    pw = 2**np.arange(B.E)
    out['cube_single_bit_max_correlation'] = {}
    for s in SEEDS:
        wire = B.wiring(s)
        for c in CELLS:
            x = B.encode(cube, c, wire)
            check(len(np.unique(x @ pw)) == 2**B.E and np.array_equal(B.encode(x, c, wire), cube), 'bijection')
            if s == SEEDS[0]:
                m = np.einsum('ni,nj->ij', 1-2.*cube, 1-2.*x[:, wire[1]])/2**B.E
                out['cube_single_bit_max_correlation'][c] = float(abs(m).max())
    return out


def grid():
    return [(c, s, False) for s in SEEDS for c in CELLS]+[(c, s, True) for s in SEEDS for c in TWINS]


def main(arch, steps, folder):
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    subprocess.run(['sh', 'results/AX25/verify.sh'], check=True)
    root = Path('research')
    head = dict(kind='header', arch=arch, steps=steps, source=sha(Path(__file__).read_bytes()),
                ax24_source=sha(Path(B.__file__).read_bytes()),
                registration=sha((root/'preregistrations/AX25.md').read_bytes()),
                digicert_tsr_sha256=sha((root/'stamps/AX25/digicert.tsr').read_bytes()),
                torch=torch.__version__, numpy=np.__version__, preflight=preflight())
    with (folder/f'{arch}.jsonl').open('x') as f, (folder/f'{arch}.pred').open('xb') as g:
        print(json.dumps(head), file=f, flush=True)
        for c, s, twin in grid():
            rec, packed = B.train(arch, c, s, steps, twin)
            g.write(packed)
            g.flush()
            print(json.dumps(rec), file=f, flush=True)
            print(arch, c, s, 'twin' if twin else '', 'T95', rec['T95'], round(rec['cpu'], 1), flush=True)
        print(json.dumps(dict(kind='end', runs=len(grid()))), file=f, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'preflight':
        print(json.dumps(preflight(), indent=1))
    else:
        signal.alarm(int(sys.argv[4]))
        main(sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]))
        signal.alarm(0)
