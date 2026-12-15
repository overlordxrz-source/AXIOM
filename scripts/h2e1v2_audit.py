"""Supplement the unchanged registration. Read terminal evidence only."""
from pathlib import Path
from statistics import mean, stdev
from math import sqrt, isclose, isfinite
import json
import subprocess

from scripts.h2e1v2_finish import ROOT, OUT, validate

ARMS = 'B0 B0L B0mv B1 B2 B3 B5'.split()
STEPS = (2000, 6000, 15000)


def interval(d):
    if len(d) != 10 or not all(map(isfinite,d)):
        raise ValueError('requires all ten paired seeds')
    m, h = mean(d), 2.262*stdev(d)/sqrt(10)
    return (m, m-h, m+h)


def sign(ci):
    _, lo, hi = ci
    return 'positive' if lo > 0 else 'negative' if hi < 0 else 'includes zero'


def match(rec, bounds):
    if not all(isclose(x, y, abs_tol=1e-12) for x,y in zip([rec['mean'],*rec['ci']],bounds,strict=True)):
        raise ValueError(('interval mismatch', rec, bounds))


def score(record):
    bits = bytes.fromhex(record['items'])
    if len(bits) != 375:
        raise ValueError('wrong test length')
    value = sum(b.bit_count() for b in bits)/3000
    if value != record['all']:
        raise ValueError('bit count disagrees')
    return value


def main():
    validate(OUT)
    if not (OUT/'summary.json').exists():
        raise ValueError('registered analysis not complete')
    official = json.loads((OUT/'summary.json').read_text())
    if official['diverged']:
        raise ValueError('audit requires complete ten-seed pairs')
    tune = list(map(json.loads,(OUT/'tune.jsonl').read_text().splitlines()))
    cfg = json.loads((ROOT/'configs/h2e1v2.json').read_text())
    if len(tune) != 21 or {(r['arm'],r['lr']) for r in tune} != {(a,x) for a in ARMS for x in cfg['lr_grid']}:
        raise ValueError('tuning grid')
    lr = {a:min((r['res'][-1]['val_ce'],r['lr']) for r in tune if r['arm']==a)[1] for a in ARMS}
    print('chosen',lr)
    commits = set()
    x = {(a,k):[] for a in ARMS for k in STEPS}
    effects = {'B0':[], 'B5':[]}
    iid = []
    for a in ARMS:
        for s in range(1,11):
            records = list(map(json.loads,(OUT/f'run_{a}_s{s}.jsonl').read_text().splitlines()))
            for r in records:
                commits.add(r['commit'])
                if r['dirty'] or r['lr'] != lr[a]:
                    raise ValueError(('provenance',a,s))
            for r in records[:-1]:
                x[a,r['step']].append(score(r['acc']['T_enc']))
            if a == 'B0':
                iid.append(score(records[-2]['acc']['T_iid']))
            if a in effects:
                mech = records[-1]['mechanism']
                if len(mech['drop_random']) != 10 or mech['base_T_enc'] != x[a,15000][-1]:
                    raise ValueError(('mechanism mismatch',a,s))
                if a=='B5' and mech['marked'] != records[-2]['events']['consolidated']:
                    raise ValueError(('wrong marked set',s))
                effects[a].append(mech['drop_marked' if a=='B5' else 'drop_top'] - mean(mech['drop_random']))
    for c in sorted(commits):
        subprocess.run(['git','diff','--exit-code','--quiet','da8b5c8',c,'--','experiments/h2e1_modvec.py',
                        'experiments/h3e1_hrlr.py','axiom/h2','axiom/universe/ops.py','axiom/hrlr/models.py',
                        'configs/h2e1v2.json'],cwd=ROOT,check=True)
    print('tracked training paths unchanged for',sorted(commits))
    print('B0 IID',mean(iid))
    for k in STEPS:
        for a in ARMS:
            if not isclose(mean(x[a,k]),official['table'][a][str(k)]['T_enc'],abs_tol=1e-12):
                raise ValueError('accuracy')
        best = max(('B0','B0L','B1','B2','B3'),key=lambda a: mean(x[a,k]))
        for tag,a in [('',best),('|vs_B0','B0'),('|vs_B0mv','B0mv')]:
            d = [v-w for v,w in zip(x['B5',k],x[a,k])]
            bounds = interval(d)
            match(official['gap'][f'T_enc@{k}'+tag],bounds)
            print(k,tag or 'selected',a,bounds,'wins',sum(v>0 for v in d),'paired',d)
    effects['H2-M_B5_minus_B0'] = [a-b for a,b in zip(effects['B5'],effects['B0'])]
    for a,d in effects.items():
        ci = interval(d)
        match(official['mechanism'][a],ci)
        print(a,ci,sign(ci))
    if sign(interval(effects['B5'])) == 'negative' and sign(interval(effects['H2-M_B5_minus_B0'])) == 'includes zero':
        print('WARNING: B5 negative with contrast including zero. Four registered labels omit this case.')
    print(official['verdict'],official['predictions'])


if __name__ == '__main__':
    main()
