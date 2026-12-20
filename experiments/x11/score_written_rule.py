"""Added AFTER the X11 stamp and BEFORE any X11 score was looked at, because an outside audit (ChatGPT, 2026-12-19) found that the frozen scorer lacks one line of the stamped protocol:
"Uninformative: if the positive control met gains less than 2 points on average, whatever the line above says". score.py stays as stamped. This file
(1) checks the frozen hashes and that the runs are complete and follow the registered folds, (2) prints the frozen scorer's output unchanged,
(3) recomputes the primary measure independently and gives the verdict, Q1, Q2 and the Brier score by the written protocol, beside the frozen ones.
python score_written_rule.py SEEDS...        (honours $X11_OUT; --smoke skips the step-count check)"""
import os, sys, io, re, json, hashlib, contextlib, numpy as np; sys.path.insert(0, 'experiments/x11'); from scipy import stats
CONV = ('raw', 'kernel', 'kernel_wide', 'pca_expert'); ARMS = ('k1s', 'k1', 'k3', 'k6', 'k12', 'k12e'); PROB = dict(Q1=.12, Q2=.65, Q3=.12, Q4=.25, Q5=.85, Q6=.75, Q7=.85)
def verdict(d, met):
    """d: gain(k12) - gain(k1) per seed; met: gain of the positive control per seed. Order as written: uninformative overrides everything; exactly 2 counts as informative"""
    h = stats.t.ppf(.975, len(d) - 1) * np.std(d, ddof=1) / len(d) ** .5; lo, hi = np.mean(d) - h, np.mean(d) + h
    if np.mean(met) < 2: return 'UNINFORMATIVE', lo, hi
    return 'RISING' if lo > 0 and np.mean(d) >= 1 else 'FLAT' if hi < 1 else 'UNDECIDED', lo, hi
def hashes():
    t = open('research/preregistrations/X11.md').read(); H = re.findall(r'^\|([\w/.]+)\|([0-9a-f]{64})\|$', t, re.M); assert len(H) == 8
    bad = [f for f, h in H if hashlib.sha256(open(f, 'rb').read()).hexdigest() != h]; assert not bad, bad; return len(H)
def check(seeds, out, plan, kinds, steps=8000):
    """every run present once, with the registered folds, training sets, step counts, feature names and shapes"""
    R, names, n = {}, None, 0
    for s in seeds:
        P = plan(s)
        for job in ['met'] + [f'{f}:{a}' for f in range(4) for a in ARMS]:
            d = json.load(open(f'{out}/run_{s}_{job.replace(":", "_")}.json')); names = names or d['names']; assert d['names'] == names and set(CONV) <= set(names) and d['seed'] == s and d['job'] == job, (s, job)
            if job == 'met': tr, held, st = kinds, kinds, steps
            else: f, a = job.split(':'); held, o = P[int(f)]; tr = o[:int(re.sub(r'\D', '', a))]; st = round((steps or 0) / 12) if a == 'k1s' else steps; assert not set(held) & set(tr)
            assert list(d['trained_on']) == list(tr) and list(d['out']) == list(held), (s, job); assert steps is None or d['steps'] == st, (s, job, d['steps'])
            for k in held: v = np.array(d['out'][k]); assert v.shape == (5, 12, 3, len(names)) and np.isfinite(v).all() and v.min() >= 0 and v.max() <= 100; R[s, 'met' if job == 'met' else a, k] = v
            n += 1
    extra = [f for s in seeds for f in os.listdir(out) if re.match(rf'run_{s}_.*\.json$', f)]; assert len(extra) == n, 'unexpected run files'
    return R, names, n
def primary(R, names, seeds, room):
    j = names.index; g = lambda v, m: v[:, :8, 1, j(m)].mean(); best = {k: max(CONV, key=lambda m: np.mean([g(R[s, 'met', k], m) for s in seeds])) for k in room}
    return {a: np.array([np.mean([g(R[s, a, k], 'net+raw') - g(R[s, a, k], best[k]) for k in room]) for s in seeds]) for a in (*ARMS, 'met')}
def main(argv):
    smoke = '--smoke' in argv; seeds = [int(a) for a in argv if a != '--smoke']; out = os.environ.get('X11_OUT', 'results/X11'); print('frozen files match the stamped hashes:', hashes())
    import run as X, score as F; room = X.ROOM; R, names, n = check(seeds, out, X.plan, list(X.X.KINDS), None if smoke else 8000); print('complete runs that follow the registered plan:', n)
    b = io.StringIO()
    with contextlib.redirect_stdout(b): F.main(seeds)
    t = b.getvalue(); print('\n===== output of the frozen scorer, unchanged =====' + t + '===== end of frozen output =====\n')
    M = primary(R, names, seeds, room); v, lo, hi = verdict(M['k12'] - M['k1'], M['met']); fz = re.search(r'interval of k12 - k1: (\S+) to (\S+); positive control (\S+)', t); assert np.allclose([lo, hi, M['met'].mean()], [float(x.rstrip('.')) for x in fz.groups()], atol=.0051)
    Q = {q[:2]: x == 'True' for q, x in re.findall(r'^(Q\d\S*) (True|False) ', t, re.M)}; assert set(Q) == set(PROB); br = lambda q: np.mean([(PROB[k] - q[k]) ** 2 for k in PROB]); W = dict(Q, Q1=v == 'RISING', Q2=v == 'FLAT')
    print(f'VERDICT BY THE WRITTEN PROTOCOL: {v}; k12 - k1 = {np.mean(M["k12"] - M["k1"]):+.2f}, 95% interval {lo:+.2f} to {hi:+.2f}; positive control {M["met"].mean():+.2f} (needs 2)'); print(f'Q1 {W["Q1"]}, Q2 {W["Q2"]} by the written protocol; frozen scorer says {Q["Q1"]}, {Q["Q2"]}'); print(f'Brier by the written protocol {br(W):.3f}; by the frozen scorer {br(Q):.3f}')
if __name__ == '__main__': main(sys.argv[1:])
