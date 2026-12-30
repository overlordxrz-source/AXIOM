"""What is a relation worth in tries? Checks of research/foundations/H1/WORTH_IN_TRIES.md. usage: theory.py"""
import numpy as np, math
from fractions import Fraction as F
rng = np.random.default_rng(1); bad = 0
def say(name, ok, extra=''):
    global bad; bad += not ok; print(('ok   ' if ok else 'FAIL ') + name, extra)
# 1. two ways, normal: expected loss saved against always the usual winner depends on v = variance of the best guess only
phi = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi); Phi = lambda x: .5 * (1 + math.erf(x / math.sqrt(2)))
gain = lambda mu, v: math.sqrt(v) * phi(abs(mu) / math.sqrt(v)) - abs(mu) * Phi(-abs(mu) / math.sqrt(v)) if v > 0 else 0.
def mc(mu, s, tau, sig, n, beta, N=400000):   # simulated: relation chooser and n-try chooser, both told the population
    d = mu + rng.normal(0, s, N); R2 = 1 - tau ** 2 / s ** 2; m = mu + R2 * (d - mu) + rng.normal(0, math.sqrt(R2) * tau, N)
    x = d + rng.normal(0, beta, N) + rng.normal(0, sig / math.sqrt(n), N); w = s ** 2 / (s ** 2 + beta ** 2 + sig ** 2 / n); g = mu + w * (x - mu); base = d if mu < 0 else 0
    return [np.mean(base - np.where(h < 0, d, 0)) for h in (m, g)]
worst = 0; ctl = 9
for _ in range(12):
    mu, s, sig = rng.normal(0, .7), rng.uniform(.5, 2), rng.uniform(.5, 4); R2 = rng.uniform(.1, .7); beta = s * math.sqrt(rng.uniform(0, .9) * (1 / R2 - 1)); n = sig ** 2 / (s ** 2 / R2 - s ** 2 - beta ** 2)
    a, b = mc(mu, s, s * math.sqrt(1 - R2), sig, n, beta); worst = max(worst, abs(a - b), abs(a - gain(mu, R2 * s * s))); ctl = min(ctl, gain(mu, s ** 4 / (s ** 2 + beta ** 2 + sig ** 2 / (3 * n))) - gain(mu, R2 * s * s))
say('normal: relation and n* tries save the same (simulated, 12 random cases)', worst < .006, f'largest difference {worst:.4f}'); say('control: three times n* saves more in every case', ctl > 0, f'smallest lead {ctl:.4f}')
sv = lambda r, s2, t2, g2: g2 * (1 / r - 1 / s2) - g2 * (1 / r - 1 / t2)
say('normal: tries saved do not depend on the precision asked for', np.ptp([sv(r, 1.7, .9, 3.) for r in (.5, .1, .01, .001)]) < 1e-9, f'{sv(.01, 1.7, .9, 3.):.4f} tries at every precision')
# 2. two states, yes/no tries right with chance p, stop when surely enough: exact expected number of tries, in fractions
def tries(p, K, start):   # start and K in units of one try's evidence; posterior odds (p/(1-p))^k ; returns E[tries], error
    up = lambda k: (lambda a: (a * p + (1 - a) * (1 - p)))(Q(k)); Q = lambda k: (p / (1 - p)) ** k / (1 + (p / (1 - p)) ** k)
    n = 2 * K - 1; a = [F(0)] * (n + 1); b = [F(0)] * (n + 1)   # E[k] = a E[k+1] + b
    for i in range(1, n + 1): k = i - K; u = up(k); d = 1 - (1 - u) * a[i - 1]; a[i] = u / d; b[i] = (1 + (1 - u) * b[i - 1]) / d
    E = [F(0)] * (n + 2)
    for i in range(n, 0, -1): E[i] = a[i] * E[i + 1] + b[i]
    return E[start + K], 1 - Q(K)
for p in (F(3, 5), F(3, 4), F(9, 10)):
    for j in (1, 2, 3):   # a relation as strong as j agreeing tries: right with chance q
        q = (p / (1 - p)) ** j / (1 + (p / (1 - p)) ** j); saved = {tries(p, K, 0)[0] - tries(p, K, j)[0] for K in range(j, 40)}; want = j * (2 * q - 1) / (2 * p - 1)
        say(f'yes/no tries right {float(p):.2f}, relation right {float(q):.3f}: saves exactly {float(want):.3f} tries at every error level', saved == {want}, f'error from {float(tries(p, j, 0)[1]):.3f} to {float(tries(p, 39, 0)[1]):.1e}')
# 3. is stopping at a fixed certainty the best plan? worked backwards with a price per wrong answer
def best(p, W, start, T=1500, M=60):
    r = float(p / (1 - p)); k = np.arange(-M, M + 1); post = 1 / (1 + r ** (-k.astype(float))); stop = W * np.minimum(post, 1 - post); V = stop.copy(); up = post * float(p) + (1 - post) * float(1 - p)
    for _ in range(T): V[1:-1] = np.minimum(stop[1:-1], 1 + up[1:-1] * V[2:] + (1 - up[1:-1]) * V[:-2])
    return V[M + start]
p = F(3, 5); d = [best(p, W, 0) - best(p, W, 2) for W in (300, 3000, 30000)]; q = F(9, 13); want = 2 * float(2 * q - 1) / float(2 * p - 1)
say('best possible plan, wrong answer costs 300, 3,000, 30,000 tries: same number saved', max(abs(x - want) for x in d) < 1e-6, f'{[round(x, 4) for x in d]} against {want:.4f}')
# 4. a relation that is sure of what it rules out saves a share instead
need = lambda K, m: m * tries(F(3, 5), K, 0)[0]; say('sure relation, 11 separate yes/no doubts cut to 4: share saved is the same at every error level', len({1 - need(K, 4) / need(K, 11) for K in range(2, 30)}) == 1, '7/11')
# 5. tries that are only a rehearsal (lasting error b2): the relation's worth grows with the tries in hand, and from n0 on no number of tries replaces it
def alone(n, s2, b2, rho): u = b2 + s2 / n; v = u / (1 + rho * u); return s2 / (v - b2) if v > b2 else math.inf   # tries alone that are as exact as n tries and the relation
s2, b2, rho = 4., .5, .6; n0 = s2 * (1 - rho * b2) / (rho * b2 ** 2); more = [alone(n, s2, b2, rho) - n for n in range(1, math.ceil(n0))]
say('rehearsal: tries saved grow with the tries in hand', all(b > a for a, b in zip(more, more[1:])), f'{more[0]:.1f}, {more[1]:.1f}, {more[4]:.1f}, {more[9]:.1f} at 1, 2, 5, 10 in hand'); say('rehearsal: finite just before n0, never replaced after it', alone(n0 * .999, s2, b2, rho) < math.inf and alone(n0 * 1.001, s2, b2, rho) == math.inf, f'n0 = {n0:.2f}')
say('exact tries: tries saved stay the same', np.ptp([alone(n, s2, 0., rho) - n for n in (1, 5, 50, 500)]) < 1e-6, f'{alone(1, s2, 0., rho) - 1:.3f} = rho x noise')
print('failures', bad)
