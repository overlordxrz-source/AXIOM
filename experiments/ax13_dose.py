"""Frozen AX13 graph dose diagnostic. Supply a new JSON output path."""
import copy
import json
from pathlib import Path
import resource
import signal
import sys
import time

import torch
from experiments import h3e2_fit as fit
from experiments.h3e2_fit import Matched, check, digest, h, sha

N = 2416


def audit(g, repeat, fresh):
    check(g.shape == (1200, 16), 'G shape')
    for idx in (repeat, fresh):
        check(idx.shape == (1200, 32), 'batch shape')
        check(idx.min() >= 48 and idx.max() < 2464, 'graph range')
        check(torch.equal(idx[:, :16], g), 'first half')
    check(torch.equal(repeat[:, 16:], g), 'not duplicated')
    check((fresh[:, 16:] != g).any(1).all(), 'fresh=repeat')


def gates(r, f, rc, fc):
    return dict(P1=5*(f-r) >= N, P2=10*r < 7*N <= 10*f, P3=100*min(rc, fc) >= 99*N)


def prepare(seed, data, size):
    pooled, balanced = fit.schedules(seed)
    fit.audit_batches(pooled, balanced)
    g = balanced[:, 16:]
    other = torch.randint(48, 2464, (1200, 16), generator=torch.Generator().manual_seed(seed+10000))
    repeat, fresh = (torch.cat([g, x], 1) for x in (g, other))
    audit(g, repeat, fresh)
    try:
        audit(g, repeat, repeat.clone())
    except ValueError as e:
        check(str(e) == 'fresh=repeat', 'wrong rejection')
    else:
        raise ValueError('accepted corrupted fresh')
    torch.manual_seed(seed)
    base = h.M.build('H', len(h.VOCAB), len(h.U.OPS), size)
    models = [Matched(copy.deepcopy(base), 0) for _ in range(2)]
    initial = digest(base)
    check(all(digest(m) == initial for m in models), 'initial parameters')
    for key, value in models[0].state_dict().items():
        check(torch.equal(value, models[1].state_dict()[key]), 'pair state')
    if seed == 221:
        old = json.loads((h.ROOT/'results/H3E2_fit/run.json').read_text())
        check(initial == old['initial'] and sha(balanced.numpy().tobytes()) == old['balanced']['batches'],
              'development replay')
    with torch.no_grad():
        single, double = [h.loss_of(models[0], h.take(data, idx), False, 0.)[0].item()
                          for idx in (g[0], repeat[0])]
    check(abs(single-double) <= 1e-5, 'duplicate CE')
    info = dict(initial=initial, single_ce=single, duplicate_ce=double, corrupt_rejected=True,
                G=sha(g.numpy().tobytes()), H=sha(other.numpy().tobytes()))
    return info, models, (repeat, fresh)


@torch.no_grad()
def score(model, graphs):
    model.eval()
    logits = torch.cat([h.logits_of(model, h.take(graphs, j)) for j in torch.arange(N).split(500)])
    check(torch.isfinite(logits).all(), 'logits')
    # Every graph has exactly ten supervised labels. Reconstruct the full mask independently.
    mask = [int(p == y) for p, y in zip(logits.argmax(-1).tolist(), graphs['ans'].tolist())]
    cross = h.exact(model, graphs)
    packed = bytes.fromhex(cross['items'])
    check([int(bit) for b in packed for bit in format(b, '08b')] == mask, 'item mask')
    check(sum(mask) / N == cross['graph'], 'exact')
    return dict(correct=sum(mask), items=cross['items'])


def train(model, data, graphs, schedule, initial):
    check(digest(model) == initial, 'start')
    opt = torch.optim.AdamW(model.parameters(), lr=.001, weight_decay=.01)
    start = time.process_time()
    for step, idx in enumerate(schedule, 1):
        opt.param_groups[0]['lr'] = .001 * min(1., step/150)
        opt.zero_grad(set_to_none=True)
        batch = h.take(data, idx)
        check((batch['ans'] != -100).sum() == 320, 'labels')
        loss = h.loss_of(model, batch, False, 0.)[0]
        check(torch.isfinite(loss), 'CE')
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1., error_if_nonfinite=True)
        opt.step()
        if step % 100 == 0:
            check(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 6_000_000_000, 'Mac RSS')
    cpu = time.process_time()-start
    check(step == 1200 and all(torch.isfinite(p).all() for p in model.parameters()), 'fit')
    return dict(**score(model, graphs), updates=step, cpu=cpu, final=digest(model),
                batches=sha(schedule.numpy().tobytes()), covered=schedule.unique().numel())


def run():
    start = time.monotonic()
    signal.alarm(240)
    torch.set_num_interop_threads(1)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    research = h.ROOT/'research'
    stamps = research/'stamps/AX13'
    reg = sha((research/'preregistrations/AX13_dose.md').read_bytes())
    dc = sha((stamps/'digicert.tsr').read_bytes())
    sc = sha((stamps/'sectigo.tsr').read_bytes())
    check(reg == '99c9d0118c05787fc8ab9b7740a4b7ee75ae4eb7ace089713c30bd237477465d'
          and dc == '61d1aa8af5f4393485a9369af0c82262094c3ec64794096351699782b332434f'
          and sc == '882bd6800362a04ad2b60bd88f18701a567c62a1494c4f9f923c2d9d0a7298bf', 'frozen inputs')
    out = dict(registration=reg, digicert_tsr_sha256=dc, sectigo_tsr_sha256=sc,
               source=sha(Path(__file__).read_bytes()), torch=torch.__version__, seeds={})
    data = fit.training()
    fit.controls(data)
    graphs = h.take(data, torch.arange(48, 2464))
    check(graphs['ans'].shape == (N, 10) and (graphs['ans'] != -100).all(), 'graph labels')
    size = json.loads((h.ROOT/'configs/h3e1b.json').read_text())['size']
    size['HRLR'].update(d=32, ff=64)
    pairs = {seed: prepare(seed, data, size) for seed in (221, 222)}
    print('preflight passed', reg, dc, flush=True)
    for seed, (info, models, batches) in pairs.items():
        for name, model, idx in zip(('repeat', 'fresh'), models, batches):
            info[name] = train(model, data, graphs, idx, info['initial'])
            print(seed, name, info[name]['correct'], info[name]['cpu'], flush=True)
        r, f = info['repeat'], info['fresh']
        info['hits'] = gates(r['correct'], f['correct'], r['covered'], f['covered'])
        out['seeds'][seed] = info
    out['hits'] = {k: all(i['hits'][k] for i in out['seeds'].values()) for k in ('P1', 'P2', 'P3')}
    out.update(elapsed=time.monotonic()-start, maxrss_mac_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
               controls=dict(oracle=[48, N], corrupted=[0, 0], mask_recount=True, labels_per_step=320))
    return out


if __name__ == '__main__':
    with Path(sys.argv[1]).open('x') as f:
        print(json.dumps(run(), allow_nan=False, indent=2), file=f)
    signal.alarm(0)
