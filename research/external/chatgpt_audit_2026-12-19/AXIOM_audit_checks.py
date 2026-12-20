"""Read-only AXIOM audit checks for the d1232a8 snapshot, including its draft X12 scorer.

Run from the root of the trusted AXIOM audit copy with Python, NumPy and SciPy.
    python -B /path/to/AXIOM_audit_checks.py

This runs repository scoring code. Use a trusted copy. All X11 and X12 verdicts
printed here are synthetic regression tests. This script neither scores live runs
nor loads X12 blind families. It reads the X11 preliminary gate.

What I reproduced on the uploaded copy, 19 December 2026
- All 2,281 internal manifest entries matched. Both OpenSSL timestamp checks
  passed for each of F010 adaptive close, X8 second close, X10 close and X11
  registration. This checks document integrity, not scientific validity.
- F010 paper checker output matched check_v2.stdout byte for byte, with 10,799
  checks and four rejected negative controls. No full proof or novelty audit.
- X8 H4 after 7 training families. L-rel found three rules in five orders.
  The fresh audits scored 284, 295 and 282 out of 300. Zero exact successes.
- X10 score tables give -0.07 and -0.05 points for familiar rules and new
  formats at 16 labels. Twelve raw arrays were omitted, so no raw replay.
- X11 gate, 34 JSON files. The same five of 16 formats clear the two-point
  threshold. The synthetic verdict failure below leaves training untouched.
- X12 is a draft. The tests below demonstrate possible behavior of the
  scorer and fitting helpers. They say nothing about actual model quality.

Action items for the research agent
1. Preserve the stamped X11 protocol and scorer. Publish a dated wrapper and
   regression tests. X11.md line 30 takes precedence if mean met gain is below
   2 points. At exactly 2 the normal rule applies. Report Q1/Q2 and the Brier
   calculation under the written rule alongside the frozen output. Validate
   seeds, folds, training counts and feature names before scoring.
2. X12 score.py lines 12-22 measure a pairing effect separately from practical
   value. Name the two conclusions explicitly. Select all feature variants on
   training-only calibration data for a deployable comparison. Keep the current
   best-on-test rival as a separate stress test. Give the met and symmetric
   checks a defined role before registering. The draft never reads sym files.
3. X12 ceiling.py uses seed 0 and the entire 256-rule panel. run.py uses
   the first 10 rules for each seed. Use task-specific ceiling_if_h_unknown
   under symmetry. Compare means with uncertainty clustered by surface, since
   one hidden symmetry serves many questions. A small excess on a finite sample
   is possible under a correct implementation. Include a deliberate leak control.
4. X12 align.py lines 20-34. Cross-validate the same prediction pipeline used
   at inference. Refit the symmetry on each training fold, including when
   scoring the no-correction option. Test against explicit refits. This affects
   the few-example comparison. The zero-example primary does not use shot().
5. X12 x12.py and run.py save the encoder but discard the trained attribute
   head in 'told'. Keep the common readout for representation comparisons.
   Also report direct prediction with the trained head as a supervised baseline.
   Evaluate whether matching improves alongside accuracy. Ranking by a known
   rule may work without recovering the correct item correspondence.
"""
import ast
import contextlib
import io
import json
from pathlib import Path
import runpy
import sys
import tempfile
from types import ModuleType
from unittest.mock import patch

import numpy as np

CONV = ('raw', 'kernel', 'kernel_wide', 'pca_expert')

def gate():
    grouped = {}
    for file in sorted(Path('results/X11').glob('gate_*.json')):
        d = json.loads(file.read_text())
        for kind, rows in d['out'].items():
            a = np.mean(np.array(rows)[:, :, 1, :], axis=(0, 1))
            key = (kind, 'all' if d['what'] == 'all16' else 'one')
            grouped.setdefault(key, []).append(dict(zip(d['names'], a)))
    passed = set()
    for (kind, mode), rows in grouped.items():
        assert len(rows) == 2
        def mean(arm):
            return np.mean([row[arm] for row in rows])
        if mean('net+raw') - max(map(mean, CONV)) >= 2:
            passed.add(kind)
    print('X11 gate recomputed', sorted(passed))
    assert passed == set(json.loads(Path('experiments/x11/room.json').read_text()))

def x11():
    # Import only the scorer. Substitute its two constants to avoid training dependencies.
    mod = ModuleType('x11')
    mod.CONV, mod.C = CONV, (4, 16, 64)
    with patch.dict(sys.modules, {'x11': mod}):
        s = runpy.run_path('experiments/x11/score.py')
    K, arms = s['K'], s['ARMS']
    names = [*CONV, 'net', 'net+raw']
    for gain, met in [(0, 1), (3, 1), (3, 2), (0, 3)]:
        def synth(seeds):
            data = {}
            for seed in seeds:
                for k in K:
                    for arm in arms:
                        v = np.full((5, 12, 3, len(names)), 70.)
                        v[..., -2:] += {'met': met, 'k12': gain}.get(arm, 0)
                        data[seed, arm, k] = (v, [t for t in K if t != k], names)
            return data
        stream = io.StringIO()
        with patch.dict(s['main'].__globals__, {'load': synth}), contextlib.redirect_stdout(stream):
            s['main'](list(range(6)))
        got = next(t for t in stream.getvalue().splitlines() if 'VERDICT' in t)
        expected = 'UNINFORMATIVE' if met < 2 else ('RISING' if gain >= 1 else 'FLAT')
        print('Synthetic X11, expected', expected, ' | ', got)

def x12():
    # Deliberately create a large pairing effect, a bad positive control and a
    # superior conventional baseline. No real data or blind modules are used.
    arms = ('true', 'none', 'shuf', 'told', 'met')
    cv = ('pca', 'ica', 'isomap', 'isomap_ica', 'gw', 'memory', 'memory_c')
    acc = {n: 70. for n in cv}
    for a in arms:
        acc[a] = acc[a+'_c'] = 63. if a == 'true' else 60.
    acc.update(oracle_up_to_h=97., ceiling_if_h_unknown=52., ridge_only=55., conventional=70.)
    ranks = {a: 70. for a in CONV}
    ranks.update({a+'+raw': 60. for a in arms})
    rows = [dict(group=g, family='synthetic', acc={f'{a}|{k}': v for a, v in acc.items()
            for k in (0,1,2,4,8,16,32)}, match={a: 50. for a in acc}, familiar16=ranks,
            new16=ranks) for g in ('blind', 'trained')]
    with tempfile.TemporaryDirectory() as tmp:
        for s in range(6):
            Path(tmp, f'eval_{s}.json').write_text(json.dumps(rows))
        stream = io.StringIO()
        with patch.dict('os.environ', {'X12_OUT': tmp}), patch.object(sys, 'argv',
                ['score.py', *map(str, range(6))]), contextlib.redirect_stdout(stream):
            runpy.run_path('experiments/x12/score.py', run_name='__main__')
        print('Synthetic X12', next(t for t in stream.getvalue().splitlines() if 'VERDICT' in t))

def check_loo():
    # Run the exact two numerical routines without importing any network.
    tree = ast.parse(Path('experiments/x12/align.py').read_text())
    env = {'np': np}
    body = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ('ridge','loo')]
    exec(compile(ast.Module(body=body, type_ignores=[]), 'align subset', 'exec'), env)
    f = np.array([-3., -2., -1., 0.])[:, None] / 3
    y = np.array([.1, .9, .9, .9])[:, None]
    grid = (.001, .01, .1, 1., 10., 100., 10000.)
    proxy = [env['loo'](f, y, l) for l in grid]
    exact = [np.mean([(env['ridge'](np.delete(f,i,0),np.delete(y,i,0),
             f[i:i+1],l)-y[i])**2 for i in range(4)]) for l in grid]
    print('X12 ridge penalty, proxy vs explicit refits', grid[np.argmin(proxy)], grid[np.argmin(exact)])
    print('Actual held-out MSE for those penalties', exact[np.argmin(proxy)], min(exact))

if __name__ == '__main__':
    gate()
    x11()
    x12()
    check_loo()
