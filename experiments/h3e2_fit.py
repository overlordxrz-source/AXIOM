"""Training only. Supply a NEW output path; see H3E2_fit registration."""
import copy
import hashlib
import json
from pathlib import Path
import random
import signal
import sys
import time

import torch
from experiments.h3e2_orbit import HELD, Matched, audit, check, digest, h


def schedules(seed):
    g = torch.Generator().manual_seed(seed)
    pooled = torch.randint(2464, (1200, 32), generator=g)
    bits = torch.randint(48, (1200, 16), generator=g)
    graphs = torch.randint(48, 2464, (1200, 16), generator=g)
    return pooled, torch.cat([bits, graphs], 1)


def audit_batches(p, b):
    check(p.shape == b.shape == (1200, 32), 'budget')
    for x in (p, b):
        check(x.min() >= 0 and x.max() < 2464, 'range')
    check(((b < 48).sum(1) == 16).all(), 'allocation')
    check(0 < (p < 48).sum() < 1500, 'pooled')


def training():
    rng = random.Random(214)
    rows = []
    for d in ('bits', 'graph'):
        for x in h.U.all_states(d):
            n = sum(x) if d == 'bits' else len(x)
            if n in HELD[d]:
                # AX6 consumes two e1 shuffles + endpoint coins per graph op.
                if d == 'graph':
                    for _ in range(2 * len(h.U.OPS)):
                        rng.shuffle(list(range(n)))
                        for _ in range(n):
                            rng.random()
                continue
            rows.extend(h.U.instance(d, 'e1', x, op, rng) for op in h.U.OPS)
    audit(rows, [])
    data = h.tensorize(rows)
    check(data['dom'].tolist() == ['bits']*48 + ['graph']*2416, 'split')
    return data


def counts(pred, ans):
    good = ((pred == ans) | (ans == -100)).all(1)
    return [int(good[:48].sum()), int(good[48:].sum())]


def controls(data):
    ans = data['ans']
    pred = ans.clamp_min(0)
    check(counts(pred, ans) == [48, 2416], 'oracle')
    pred[:, 0] = 1 - pred[:, 0]
    check(counts(pred, ans) == [0, 0], 'corruption')


def forecasts(pair):
    p, b = pair
    return [5*(b[0]-p[0]) >= 48, 20*(p[1]-b[1]) >= 2416,
            not any(10*x >= 7*48 and 10*y >= 7*2416 for x, y in pair)]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def run():
    signal.alarm(110)
    start = time.monotonic()
    torch.set_num_interop_threads(1)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    reg = h.ROOT/'research/preregistrations/H3E2_fit.md'
    result = dict(registration=sha(reg.read_bytes()), source=sha(Path(__file__).read_bytes()),
                  seed=221, torch=torch.__version__, domains=['bits', 'graph'])
    data = training()
    controls(data)
    batches = schedules(221)
    audit_batches(*batches)
    cfg = json.loads((h.ROOT/'configs/h3e1b.json').read_text())
    cfg['size']['HRLR'].update(d=32, ff=64)
    torch.manual_seed(221)
    base = h.M.build('H', len(h.VOCAB), len(h.U.OPS), cfg['size'])
    models = [Matched(copy.deepcopy(base), 0) for _ in batches]
    result['initial'] = digest(base)
    check(all(digest(m) == digest(base) for m in models), 'pair')
    opts = [torch.optim.AdamW(m.parameters(), lr=.001, weight_decay=.01) for m in models]
    cpu = [0., 0.]
    for step in range(1, 1201):
        for i in (step % 2, 1-step % 2):
            tick = time.process_time()
            m, opt = models[i], opts[i]
            opt.param_groups[0]['lr'] = .001 * min(1., step/150)
            opt.zero_grad(set_to_none=True)
            loss = h.loss_of(m, h.take(data, batches[i][step-1]), False, 0.)[0]
            check(torch.isfinite(loss), 'loss')
            loss.backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(), 1., error_if_nonfinite=True)
            opt.step()
            cpu[i] += time.process_time()-tick
    pair = []
    with torch.no_grad():
        for name, m, idx, seconds in zip(('pooled', 'balanced'), models, batches, cpu):
            check(all(torch.isfinite(p).all() for p in m.parameters()), 'parameters')
            m.eval()
            logits = torch.cat([h.logits_of(m, h.take(data, j))
                                for j in torch.arange(2464).split(500)])
            check(torch.isfinite(logits).all(), 'logits')
            pred = logits.argmax(-1)
            pair.append(counts(pred, data['ans']))
            cross = h.exact(m, data)
            check([cross['bits'], cross['graph']] == [pair[-1][0]/48, pair[-1][1]/2416], 'score')
            result[name] = dict(correct=pair[-1], updates=len(idx), draws=idx.numel(),
                                bit_draws=int((idx < 48).sum()), cpu=seconds, final=digest(m),
                                batches=sha(idx.numpy().tobytes()), items=cross['items'])
    result.update(hits=forecasts(pair), elapsed=time.monotonic()-start)
    return result


if __name__ == '__main__':
    with Path(sys.argv[1]).open('x') as f:
        print(json.dumps(run(), allow_nan=False, indent=2), file=f)


