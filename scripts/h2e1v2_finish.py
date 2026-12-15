"""Wait for the existing driver, then score once. Never launch or repair training."""
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results/H2E1v2'


def validate(folder):
    expected = {f'run_{a}_s{s}.jsonl': (a, s)
                for a in 'B0 B0L B0mv B1 B2 B3 B5'.split() for s in range(1, 11)}
    delta = set(expected) ^ {p.name for p in folder.glob('run_*.jsonl')}
    if delta:
        raise ValueError(f'grid mismatch {sorted(delta)}')
    for name, key in expected.items():
        rows = [json.loads(line) for line in (folder / name).read_text().splitlines()]
        if not rows or any((r['arm'], r['seed']) != key for r in rows):
            raise ValueError(f'identity {name}')
        if rows[-1].get('diverged'):
            print('registered divergence', name, flush=True)
            continue
        if (len(rows) != 4 or not rows[-1].get('final') or
                [r['step'] for r in rows if 'acc' in r] != [2000, 6000, 15000] or
                any(r.get('final') or r.get('diverged') for r in rows[:-1])):
            raise ValueError(f'incomplete {name}')


if __name__ == '__main__':
    limit = time.monotonic() + 4 * 3600
    print('waiting for runs done', time.ctime(), flush=True)
    while not any(x.startswith('runs done ') for x in (OUT / 'driver.log').read_text().splitlines()):
        if time.monotonic() >= limit:
            raise SystemExit('driver timeout')
        time.sleep(30)
    validate(OUT)
    print('grid complete', time.ctime(), flush=True)
    subprocess.run([sys.executable, 'experiments/h2e1_modvec.py', 'analyse', 'configs/h2e1v2.json'],
                   cwd=ROOT, check=True, timeout=180)
    json.loads((OUT / 'summary.json').read_text())
    print('analysis complete, pending review', time.ctime())
