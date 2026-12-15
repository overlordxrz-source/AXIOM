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


def decode(t):
    if t[0] == 'bits':
        check(len(t) == 6 and set(t[1:]) <= {'b0', 'b1'}, 'bit tokens')
        return tuple(int(x[1]) for x in t[1:])
    check(t[:2] == ['graph', 'edges'] and t[-1] == 'end' and len(t)%3 == 0, 'edges')
    edges = set()
    for i in range(2, len(t)-1, 3):
        check(all(x in ('v0','v1','v2','v3','v4') for x in t[i:i+2]), 'vertex')
        e = tuple(sorted(int(x[1:]) for x in t[i:i+2]))
        check(e in h.U.PAIRS and e not in edges and t[i+2] == ';', 'edge')
        edges.add(e)
    return frozenset(edges)


def audit(train, val):
    def keys(rows):
        return {key for r in rows for key in (
            r['state'], r['state_after_first'], r['domain']+':'+''.join(map(str, r['answer'])))}
    check(keys(train).isdisjoint(keys(val)), 'state overlap')
    check({tuple(r['tokens']) for r in train}.isdisjoint(tuple(r['tokens']) for r in val),
          'token overlap')
    for held, rows in enumerate((train, val)):
        check(len({(r['state'], r['ops']) for r in rows}) == len(rows), 'duplicate')
        for r in rows:
            check(r['tokens'][-2:] == ['|', r['ops']], 'operation')
            x = decode(r['tokens'][:-2])
            check(h.U.state_key(r['domain'], x) == r['state'], 'source')
            y = h.U.apply_op(r['domain'], x, r['ops'])
            check(y == decode(r['tokens_after_first']), 'TP tokens')
            check(h.U.canonical(r['domain'], y) == r['answer'], 'answer')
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
    expected = {(s, mode) for s in range(2) for mode in ['full', 'off', 'detach']}
    check(set(CELLS) == expected and len(CELLS) == 6, 'cells')
    seen = set()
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
                estimate = time.monotonic()-start + 90 + (time.monotonic()-begin)*((224-seed)*40-1)
                emit(seed=seed, initial=digest(base), projected=estimate)
                check(estimate < 3600, 'projection')
            if step % 100 == 0:
                emit(seed=seed, step=step, elapsed=time.monotonic()-start)
            if step in (600, 1200):
                for k, m in models.items():
                    a, bval = score(m, train), score(m, val)
                    check(all(0 <= v <= 1 for d in (a, bval) for v in d.values()), 'accuracy')
                    emit(seed=seed, step=step, fixed=k[0], mode=k[1], cpu=cpu[k],
                         batches=batches.hexdigest(), train=a, val=bval)
                    seen.add((seed, step, k))
                check({c for s, t, c in seen if (s,t)==(seed,step)} == expected, 'checkpoint')
    check(len(seen) == 36, 'incomplete')
    emit(complete=True)


if __name__ == '__main__':
    run()
