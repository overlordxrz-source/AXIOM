"""Frozen scorer for X2 (committed with the protocol, before the run)."""
import json
import sys
from pathlib import Path

ABEL, BAD = ('Z48', 'Z2xZ24', 'Z4xZ12'), ('D24', 'isotope')


def load(folder):
    rows, bodies = [], []
    for p in sorted(Path(folder).glob('part*.jsonl')):
        lines = [json.loads(x) for x in p.read_text().splitlines()]
        assert lines[-1].get('kind') == 'end', p
        bodies += [r for r in lines if r.get('kind') == 'body']
        rows += [r for r in lines if 'arm' in r]
    assert len(rows) == 96, len(rows)
    return rows, bodies


def score(rows, bodies):
    sel = lambda arm, tabs, f=None: [r for r in rows if r['arm'] == arm and r['table'] in tabs and (f is None or r['frac'] == f)]
    valid = {b['seed']: b['curve'][-1][3] >= .99 for b in bodies}
    ft = {(r['seed'], r['table']): r['held'] for r in sel('FT', ('Z48', 'Z2xZ24'), .1)}
    return dict(
        bodies_valid=valid,
        hits={'X2-a': all(r['held'] >= .95 for r in sel('ALIGN', ABEL, .3)),
              'X2-b': all(r['held'] <= .30 for r in sel('RANDOM', ABEL+BAD+('comm_isotope',))),
              'X2-c': all(r['held'] <= .60 for r in sel('ALIGN', BAD)),
              'X2-d': all(r['held'] >= .90 for r in sel('ALIGN', ('Z48', 'Z2xZ24'), .1)),
              'X2-e': all(r['held'] <= .50 for r in sel('SCRATCH', ('Z48', 'Z2xZ24'), .1)),
              'X2-f': all(r['held'] >= ft[r['seed'], r['table']] for r in sel('ALIGN', ('Z48', 'Z2xZ24'), .1)),
              'X2-g': all(r['accept'] == (r['table'] in ABEL) for r in sel('ALIGN', ABEL+BAD+('comm_isotope',)))},
        random_max=max(r['held'] for r in sel('RANDOM', ABEL+BAD+('comm_isotope',))),
        table={f"{r['arm']}/{r['table']}/{r['frac']}/{r['seed']}": dict(held=round(r['held'], 4), val=round(r['val'], 4),
                                                                      accept=r['accept'], step=r['step']) for r in rows})


if __name__ == '__main__':
    print(json.dumps(score(*load(sys.argv[1])), indent=1))
