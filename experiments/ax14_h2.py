"""AX14 H2 only. Run from repo root with a fresh output directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'
import numpy as np

N = 4096
LAWS = dict(fit1=[1]+[0]*7, fit4=[1]*4+[0]*4, design=[.75]*2+[0]*6,
            heldA=[1.25]*3+[0]*5, heldB=[.1]*4+[.8]*4)


def choose(scores):
    if not np.isfinite(scores).all():
        raise ArithmeticError('nonfinite score')
    return np.where(scores.max(1) > 0, scores.argmax(1), -1)


def gain(z, beta):
    g = z**2 - 2*z*beta
    base = ((z-beta)**2).sum(1)
    for j in range(z.shape[1]):
        after = z.copy()
        after[:, j] = 0
        np.testing.assert_allclose(g[:, j], base-((after-beta)**2).sum(1), atol=1e-12, rtol=0)
    return g


def generate(seed, magnitudes):
    rng = np.random.default_rng(seed)
    beta = rng.permuted(np.tile(magnitudes, (N, 1)), axis=1) * rng.choice([-1, 1], (N, 8))
    sigma = rng.choice([.25, .75], (N, 1))
    z = beta + sigma*rng.standard_normal(beta.shape)
    u = beta + sigma*rng.standard_normal(beta.shape)
    return dict(beta=beta, sigma=sigma, z=z, u=u, truth=gain(z, beta))


def features(data, model):
    z = data['z']
    u = np.roll(data['u'], 1, axis=0) if model == 'rolled' else data['u']
    return np.stack([np.ones_like(z), z**2, np.broadcast_to(data['sigma']**2, z.shape),
                     z**4 if model == 'local' else z*u], axis=-1)


def stats(x):
    mean = float(x.mean())
    se = float(x.std(ddof=1)/np.sqrt(len(x)))
    return dict(mean=mean, se=se, lower=mean-1.96*se, upper=mean+1.96*se)


def score(data, coef):
    z, u, g = (data[k] for k in ('z', 'u', 'truth'))
    actions = dict(none=np.full(N, -1), least=np.abs(z).argmin(1), probe=choose(z**2-2*z*u),
                   local=choose(features(data, 'local') @ coef['local']),
                   context=choose(features(data, 'context') @ coef['context']),
                   rolled=choose(features(data, 'rolled') @ coef['context']), oracle=choose(g))
    gains = {}
    for name, a in actions.items():
        x = np.where(a == -1, 0., g[np.arange(N), a])
        if not np.all(x <= np.maximum(0, g.max(1))):
            raise ArithmeticError('oracle violated')
        data[name+'_action'], data[name+'_gain'] = a, x
        gains[name] = x
    np.testing.assert_array_equal(gains['oracle'], np.maximum(0, g.max(1)))
    return dict(policies={k: dict(**stats(x), deletions=int((actions[k]>=0).sum()))
                          for k, x in gains.items()},
                paired={k: stats(gains['context']-gains[k]) for k in ('none','least','probe','local','rolled')})


def main(out):
    protocol = Path('research/preregistrations/AX14.md')
    stamps = Path('research/stamps/AX14')
    files = [protocol, stamps/'request.tsq', stamps/'digicert.tsr', stamps/'sectigo.tsr']
    for path in files:
        if path.read_bytes() != subprocess.check_output(['git','show',f'd03b542:{path}']):
            raise ValueError(f'not signed revision: {path}')
    subprocess.run(['sh','scripts/verify_stamp.sh',protocol,stamps], check=True)
    out.mkdir(parents=True, exist_ok=False)
    seeds = dict(zip(LAWS, range(4101,4106), strict=True))
    result = dict(numpy=np.__version__, seeds=seeds, episodes=N,
                  sha256={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in files+[Path(__file__)]},
                  probes_per_episode=dict(none=0, least=0, local=0, probe=1, context=1, rolled=1))
    fit = {k: generate(seeds[k], LAWS[k]) for k in ('fit1','fit4')}
    support = {}
    for k, d in fit.items():
        g = d['truth']
        support[k] = int(((g.max(1)>=.05) & (g.min(1)<=-.05)).sum())
        np.savez(out/(k+'.npz'), **d)
    result['support_counts'] = support
    def finish():
        with (out/'summary.json').open('x') as f:
            json.dump(result, f, indent=2, allow_nan=False)
        print(support, result['status'])
    if min(support.values()) < .1*N:
        result['status'] = 'stop before fit'
        return finish()
    y = np.concatenate([d['truth'].ravel() for d in fit.values()])
    coef = {}
    for model in ('local','context'):
        X = np.concatenate([features(d, model).reshape(-1,4) for d in fit.values()])
        w, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
        if rank != 4 or not np.isfinite(w).all():
            raise ArithmeticError('invalid fit')
        coef[model] = w
    result['coefficients'] = {k:v.tolist() for k,v in coef.items()}
    scores = result['scores'] = {}
    for k in ('design','heldA','heldB'):
        d = generate(seeds[k], LAWS[k])
        scores[k] = score(d, coef)
        np.savez(out/(k+'.npz'), **d)
    held = [scores[k]['paired'] for k in ('heldA','heldB')]
    result['context_beats_local_both'] = all(h['local']['mean']>0 for h in held)
    result['full_gate'] = all(h[k]['mean']>.01 and h[k]['lower']>0 for h in held
                              for k in ('none','least','probe','local'))
    result['held_context_minus_rolled'] = sum(h['rolled']['mean'] for h in held)/2
    result['status'] = 'complete'
    finish()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=Path('results/AX14_h2'))
    main(parser.parse_args().out)
