"""Audit the frozen grid and supplement the original analysis with CE and N1."""
import json
import math
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
CELLS = [
    ('H', 0, 'base'), ('H', 1, 'base'), ('H', .1, 'base'), ('H', 1, 'detach_enc'),
    ('H', 1, 'ema_target'), ('H', 1, 'ema_norm'), ('V', 1, 'base'), ('V', 0, 'base'),
]


def check(ok, label):
    if not ok:
        raise ValueError(label)


def score(folder):
    expected = {f'run_C{i}_s{s}.jsonl' for i in range(8) for s in range(11, 17)}
    check({p.name for p in folder.glob('run_*.jsonl')} == expected, 'grid')
    fails, growth = {}, {}
    for i, spec in enumerate(CELLS):
        c = f'C{i}'
        vals, ce, ratios = [], [], []
        for s in range(11, 17):
            p = folder / f'run_{c}_s{s}.jsonl'
            rows = [json.loads(x) for x in p.read_text().splitlines()]
            for r in rows:
                check((r['cell'], r['seed'], r['lr']) == (c, s, .001), p)
                check((r['arm'], r['lam'], r['variant']) == spec, p)
                check(not r.get('diverged') and all(math.isfinite(x) for x in r.values() if isinstance(x, float)), p)
            checkpoints = [r for r in rows if 'val' in r]
            check([r['step'] for r in checkpoints] == [1000, 2000, 4000, 8000], p)
            diag = [r for r in rows if 'diag_step' in r]
            check([r['diag_step'] for r in diag] == ([250, 500, 1000, 2000, 4000] if spec[1] else []), p)
            check(len(rows) == len(checkpoints) + len(diag), p)
            vals.append(checkpoints[-1]['val'])
            ce.append(checkpoints[-1]['val_ce'])
            if c in ('C1', 'C6'):
                ratios.append(diag[-1]['var_den'] / diag[0]['var_den'])
        fails[c] = sum(v < .9 for v in vals)
        print(c, 'fails', fails[c], 'mean val', mean(vals), 'mean CE', mean(ce))
        if ratios:
            growth[c] = sum(x >= 100 for x in ratios)
            print(c, 'growth', ratios, 'hits', growth[c])
    print(dict(N1a=growth['C1'] >= 4, N1b=fails['C3'] <= fails['C0'] + 1,
               N1c=fails['C5'] >= fails['C0'] + 2, N1d=growth['C6'] >= 4))


if __name__ == '__main__':
    score(ROOT / 'results/H3E1b')
