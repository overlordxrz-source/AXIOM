"""AX6 structural holdout. Run via scripts.orbit_watch."""
import copy
import hashlib
import json
import random
import time

import torch
from torch.nn import functional as F

from axiom.hrlr.scale import Workspace, fixed_rms
from experiments.h3e2_size import h, check, digest, emit
from experiments.h3e2_smoke import grad

HELD = {'bits': {2, 3}, 'graph': {4, 6}}
CELLS = [(s, mode) for s in (0, 1) for mode in ('off', 'full', 'detach')]


def audit(train, val):
    def keys(rows):
        return {key for r in rows for key in (
            r['state'], r['state_after_first'], r['domain']+':'+''.join(map(str, r['answer'])))}
    check(keys(train).isdisjoint(keys(val)), 'state overlap')
    check({tuple(r['tokens']) for r in train}.isdisjoint(tuple(r['tokens']) for r in val),
          'token overlap')
    for held, rows in enumerate((train, val)):
        for r in rows:
            check((sum(r['answer']) in HELD[r['domain']]) == bool(held), 'orbit')
            check(r['state_after_first'] == r['domain']+':'+''.join(map(str, r['answer'])), 'target')


def splits():
    rng = random.Random(214)
    train, val = [], []
    for d in HELD:
        for x in h.U.all_states(d):
            dest = val if sum(h.U.canonical(d, x)) in HELD[d] else train
            dest.extend(h.U.instance(d, 'e1', x, op, rng) for op in h.U.OPS)
    audit(train, val)
    try:
        audit(train + val[:1], val)
    except ValueError as e:
        check(str(e) == 'state overlap', 'wrong negative control')
    else:
        raise ValueError('leak missed')
    check((len(train), len(val)) == (2464, 1760), 'split size')
    return train, val


class Matched(Workspace):
    def project(self, z):
        return self.fixed * fixed_rms(z) + (1-self.fixed) * z


def losses(m, b, mode):
    ce = h.loss_of(m, b, False, 0.)[0]
    z = m.encode(b['st'], b['st'] == h.PAD)
    gate = int(mode != 'detach')
    pred = m.flat(m.step(gate*z + (1-gate)*z.detach(), b['ops'][:, 0]))
    with torch.no_grad():
        target = m.flat(m.encode(b['tp'], b['tp'] == h.PAD))
    tp = F.mse_loss(pred, target)/(target.var(0).mean()+1e-6)
    return ce + int(mode != 'off') * tp, tp


def score(m, data):
    acc = h.exact(m, data)
    return {d: acc[d] for d in HELD}


def run():
    start = time.monotonic()
    torch.set_num_threads(4)
    cfg = json.loads((h.ROOT/'configs/h3e1b.json').read_text())
    cfg['size']['HRLR'].update(d=32, ff=64)
    train, val = map(h.tensorize, splits())
    emit(git=h.git_state(), sizes=[len(x['st']) for x in (train, val)], controls='split passed')
    for seed in (221, 222, 223):
        torch.manual_seed(seed)
        base = h.M.build('H', len(h.VOCAB), len(h.U.OPS), cfg['size'])
        models = {k: Matched(copy.deepcopy(base), k[0]) for k in CELLS}
        check(all(digest(m) == digest(base) for m in models.values()), 'initialization')
        opts = {k: torch.optim.AdamW(m.parameters(), lr=.001, weight_decay=cfg['wd'])
                for k, m in models.items()}
        cpu = dict.fromkeys(CELLS, 0.)
        gen = torch.Generator().manual_seed(seed)
        batches = hashlib.sha256()
        begin = time.monotonic()
        for step in range(1, 1201):
            idx = torch.randint(0, len(train['st']), (32,), generator=gen)
            batches.update(idx.numpy().tobytes())
            b = h.take(train, idx)
            offset = step % len(CELLS)
            for k in CELLS[offset:]+CELLS[:offset]:
                tick = time.process_time()
                m, opt = models[k], opts[k]
                opt.param_groups[0]['lr'] = .001 * min(1., step/150)
                opt.zero_grad(set_to_none=True)
                loss, tp = losses(m, b, k[1])
                if step == 1:
                    g = grad(tp, m.base.enc)
                    check(g == 0 if k[1] == 'detach' else g > 0, 'source gradient')
                    check(grad(tp, m.base.trans) > 0, 'transition gradient')
                check(torch.isfinite(loss), 'loss')
                loss.backward()
                torch.nn.utils.clip_grad_norm_(m.parameters(), 1., error_if_nonfinite=True)
                opt.step()
                check(all(torch.isfinite(p).all() for p in m.parameters()), 'parameter')
                cpu[k] += time.process_time()-tick
            if step == 30:
                estimate = (time.monotonic()-begin)*120
                emit(seed=seed, initial=digest(base), projected=estimate)
                check(estimate < 3600, 'projection')
            if step % 100 == 0:
                emit(seed=seed, step=step, elapsed=time.monotonic()-start)
            if step in (600, 1200):
                for k, m in models.items():
                    emit(seed=seed, step=step, fixed=k[0], mode=k[1], cpu=cpu[k],
                         batches=batches.hexdigest(), train=score(m, train), val=score(m, val))
    emit(complete=True)


if __name__ == '__main__':
    run()
