"""AX17 H2 only. From repository root: python -m experiments.ax17_h2 --out NEW_DIR"""
import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import platform
import signal
import subprocess
import time

START = time.perf_counter()
CPU = time.process_time()
if __name__ == '__main__':
    signal.alarm(90)
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[k] = '1'
import numpy as np
from experiments.ax14_h2 import N, generate, stats

STAMP = '823ab6c1b02c0e389bc0c5fd911f94cf026c1ce359abf459f98a7c8bf683d6b5'
LAWS = dict(fit1=[1,1]+[0]*6, fit2=[.6]*5+[0]*3, A=[1.4]+[0]*7, B=[.15]*4+[.45]*2+[.9]*2)
SEEDS = dict(zip(LAWS, range(5701,5705), strict=True))
ROWS = np.arange(N)
TESTS = dict(P1=('rank_cal','est_zero'), P2=('util_zero','est_zero'), P3=('rank_cal','fixed'))


def decide(s, t):
    if not np.isfinite(s).all():
        raise ArithmeticError('nonfinite scores')
    return np.where(s.max(1)>t, s.argmax(1), -1)


def best_threshold(grid):
    return max(grid, key=lambda x:(x[1], -abs(x[0]), -x[0]))[0]


def reward(g, a):
    r = np.where(a<0, 0., g[ROWS,a])
    if not np.all(r <= np.maximum(0., g.max(1))):
        raise ArithmeticError('oracle bound')
    return r


def score(d, a):
    z, u = d['z'], d['u']
    projection = (-1815 + 3239*z**2 + 4620*d['sigma']**2 - 5290*z*u)/7859
    return a*(z**2-2*z*u) + (1-a)*projection


def metrics(g, s):
    forced = reward(g, s.argmax(1))
    return dict(mse=float(((s-g)**2).mean()), forced=float(forced.mean()))


def realized(g, s, t):
    a = decide(s,t)
    return dict(threshold=t, acting=int((a>=0).sum()), gain=float(reward(g,a).mean()))


def fit(d, c):
    g = d['truth']
    grid = []
    for i in range(21):
        s = score(d,i/20)
        grid.append(dict(alpha=i/20, **metrics(g,s), **realized(g,s,0)))
    alphas = dict(est=min(grid,key=lambda x:x['mse'])['alpha'],
                  rank=max(grid,key=lambda x:x['forced'])['alpha'],
                  util=max(grid,key=lambda x:x['gain'])['alpha'])
    calibration, policies = {}, {}
    for name, a in alphas.items():
        s = score(c,a)
        rows = [realized(c['truth'],s,i/20) for i in range(-10,11)]
        calibration[name] = rows
        policies[name+'_zero'] = (a,0)
        policies[name+'_cal'] = (a,best_threshold([(r['threshold'],r['gain']) for r in rows]))
    policies['fixed'] = (1,0)
    return dict(grid=grid, calibration=calibration, policies=policies)


def evaluate(d, policies):
    g = d['truth']
    summary, gains = {}, {}
    for name in [*policies, 'none','oracle']:
        info = {}
        if name in policies:
            alpha,t = policies[name]
            s = score(d,alpha)
            a = decide(s,t)
            info = metrics(g,s)
            d[name+'_score'] = s
        else:
            a = decide(g if name=='oracle' else np.zeros_like(g),0)
        r = reward(g,a)
        gains[name] = d[name+'_gain'] = r
        d[name+'_action'] = a
        count = int((a>=0).sum())
        summary[name] = dict(**info, **stats(r), acting=count,
                             gain_when_acting=float(r.sum()/count) if count else None,
                             probes=N if name in policies else 0)
    np.testing.assert_array_equal(gains['oracle'],np.maximum(0,g.max(1)))
    np.testing.assert_array_equal(gains['none'],np.zeros(N))
    pairs = {i+'-'+j:stats(gains[i]-gains[j]) for i,j in itertools.permutations(gains,2)}
    checks = {}
    for key,(i,j) in TESTS.items():
        delta = pairs[i+'-'+j]
        checks[key] = delta['mean']>.01 and delta['lower']>0
    return dict(summary=summary, paired=pairs, checks=checks)


def controls():
    s = np.zeros((N,8))
    np.testing.assert_array_equal(decide(s,0),np.full(N,-1))
    s[ROWS,ROWS%8] = 1
    np.testing.assert_array_equal(reward(s,decide(s,0)),np.ones(N))
    np.testing.assert_array_equal(reward(s,decide(np.roll(s,1,axis=1),0)),np.zeros(N))
    s[0,0] = np.nan
    try:
        decide(s,0)
    except ArithmeticError:
        return
    raise ArithmeticError('accepted NaN')


def main(out):
    out.mkdir(parents=True,exist_ok=False)
    np.seterr(all='raise')
    protocol = Path('research/preregistrations/AX17.md')
    stamps = Path('research/stamps/AX17')
    source = Path('experiments/ax17_h2.py')
    paths = [protocol, stamps/'digicert.tsr', stamps/'sectigo.tsr', stamps/'request.tsq',
             Path('scripts/verify_stamp.sh'), Path('experiments/ax14_h2.py')]
    hashes = {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths+[source]}
    (out/source.name).write_bytes(source.read_bytes())
    if hashes[str(paths[1])] != STAMP:
        raise ValueError('wrong receipt')
    for p in paths:
        rev = '4552a54' if p==paths[-1] else 'edc2bdb'
        if p.read_bytes()!=subprocess.check_output(['git','show',rev+':'+str(p)]):
            raise ValueError(str(p))
    subprocess.run(['sh',paths[4],protocol,stamps],check=True)
    controls()
    print('controls passed',flush=True)
    data, support = {}, {}
    for name in ('fit1','fit2'):
        d = data[name] = generate(SEEDS[name],LAWS[name])
        np.savez(out/(name+'.npz'),**d)
        g = d['truth']
        support[name] = int(((g.max(1)>=.05)&(g.min(1)<=-.05)).sum())
    print('support',support,flush=True)
    if min(support.values()) < N*.1:
        raise ValueError('stop before fit')
    fitted = fit(data['fit1'],data['fit2'])
    print('policies',fitted['policies'],flush=True)
    result = dict(sha256=hashes, numpy=np.__version__, python=platform.python_version(),
                  episodes=N, laws=LAWS, seeds=SEEDS, support=support, fit=fitted, held={})
    for name in ('A','B'):
        d = generate(SEEDS[name],LAWS[name])
        result['held'][name] = evaluate(d,fitted['policies'])
        np.savez(out/(name+'.npz'),**d)
    result['hits'] = {p:all(h['checks'][p] for h in result['held'].values()) for p in TESTS}
    result.update(cpu_s=time.process_time()-CPU, wall_s=time.perf_counter()-START)
    with (out/'summary.json').open('x') as f:
        json.dump(result,f,indent=2,allow_nan=False)
    print(result['hits'],result['cpu_s'],result['wall_s'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    main(parser.parse_args().out)
