"""Training-only H3-E2 preflight. No inference about transfer."""
import json
import math
import resource
from pathlib import Path
import torch
from torch.nn import functional as F

from axiom.hrlr.scale import Workspace, fixed_rms
from experiments.h3e1b_tp import H3, tp_term


def check(condition, message):
    if not condition:
        raise ValueError(message)


def norm(z):
    return z.flatten(1).square().mean(1).sqrt()


def grad(loss, module):
    parts = torch.autograd.grad(loss, list(module.parameters()), allow_unused=True, retain_graph=True)
    return math.sqrt(sum(float(g.square().sum()) for g in parts if g is not None))


def trial(cfg, batch, arm, fixed, mode):
    torch.manual_seed(211)
    base = H3.M.build(arm, len(H3.VOCAB), len(H3.U.OPS), cfg['size'])
    model = Workspace(base, fixed)
    opt = torch.optim.AdamW(model.parameters(), lr=.001, weight_decay=cfg['wd'])
    eligible = (batch['olen'] > 0) & batch['tp_ok']
    b = int(eligible.sum())
    check(b >= 2, 'variance undefined')
    with torch.no_grad():
        if not fixed:
            check(torch.equal(H3.logits_of(base, batch), H3.logits_of(model, batch)), 'logits')
    log = []
    for step in range(4):
        opt.zero_grad(set_to_none=True)
        with torch.no_grad():
            x = batch['st'][eligible]
            z = model.encode(x, x == H3.PAD)
            w = model.step(z, batch['ops'][eligible, 0])
            err = max(float((norm(v)-1).abs().max()) for v in (z,w))
            if fixed:
                check(err < 1e-5, 'scale')
        logits = H3.logits_of(model, batch)
        loss = F.cross_entropy(logits.flatten(0,1), batch['ans'].flatten(), ignore_index=-100)
        row = dict(ce=loss.item(), rms_error=err)
        if mode != 'off':
            state = {}
            tp = tp_term(model, batch, mode, None, state)
            enc, trans = grad(tp, base.enc), grad(tp, base.trans)
            check(math.isfinite(enc) and math.isfinite(trans) and trans > 0, 'invalid gradients')
            check((enc == 0) == (mode == 'detach_enc'), 'gradient path')
            if fixed:
                check(state['last_var'] <= b/(b-1)+1e-5, 'variance bound')
            row.update(tp=tp.item(), enc=enc, trans=trans, var=state['last_var'])
            loss = loss + tp
        check(torch.isfinite(loss), 'loss')
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1., error_if_nonfinite=True)
        opt.step()
        check(all(torch.isfinite(p).all() for p in model.parameters()), 'parameters')
        log.append(row)
    return dict(arm=arm, fixed=fixed, mode=mode, eligible=b, steps=log)


if __name__ == '__main__':
    torch.set_num_threads(1)
    sample = torch.arange(1., 13.).reshape(2, 2, 3)
    check(torch.allclose(norm(100*sample), 100*norm(sample)), 'raw scale')
    check(torch.allclose(fixed_rms(sample), fixed_rms(100*sample)), 'projected scale')
    cfg = json.loads((Path(__file__).resolve().parents[1]/'configs/h3e1b.json').read_text())
    data = H3.U.build_splits(dict(cfg['universe'], n_train=48, n_val=0, n_test=0), 211)
    check(all(not v for k,v in data.items() if k != 'train'), 'unexpected split')
    batch = H3.tensorize(data['train'])
    for arm in ('H', 'V'):
        for fixed in (False, True):
            for mode in ('off', 'base', 'detach_enc'):
                print(json.dumps(trial(cfg, batch, arm, fixed, mode), allow_nan=False), flush=True)
                check(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1024**3, 'macOS RSS')
