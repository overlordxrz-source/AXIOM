"""AX12 HRLR only. Run as a module with a fresh JSON output filename."""
import copy
import hashlib
import json
from pathlib import Path
import resource
import signal
import sys
import time

import torch
from torch.nn.functional import cross_entropy
from experiments import h3e2_fit as fit
from experiments.h3e2_fit import Matched, check, digest, h, sha


NAMES = ('joint', 'graph_joint', 'graph_graph')


def objective(logits, ans, arm):
    # 16 bits followed by 16 graphs; preserve the full forward pass in every arm.
    x = logits.flatten(0, 1)
    y = ans.flatten()
    joint = cross_entropy(x, y, ignore_index=-100)
    with torch.no_grad():
        terms = cross_entropy(x, y, reduction='none').view_as(ans)
        bits, graphs = terms.chunk(2)
        total = (ans != -100).sum()
        ng = (ans[16:] != -100).sum()
        check(total == 240 and ng == 160, 'label counts')
        difference = abs(joint - (bits.sum() + graphs.sum()) / total).item()
        torch.testing.assert_close(joint, (bits.sum() + graphs.sum()) / total)
    if arm == 0:
        return joint, difference
    masked = ans.clone()
    masked[:16] = -100
    denom = total if arm == 1 else ng
    loss = cross_entropy(x, masked.flatten(), reduction='sum') / denom
    torch.testing.assert_close(loss.detach(), graphs.sum() / denom)
    return loss, difference


def train(base, data, schedule, arm):
    model = Matched(copy.deepcopy(base), 0)
    check(digest(model) == digest(base), 'initialization')
    opt = torch.optim.AdamW(model.parameters(), lr=.001, weight_decay=.01)
    draws = hashlib.sha256()
    max_error = 0.
    start = time.process_time()
    for step, idx in enumerate(schedule, 1):
        opt.param_groups[0]['lr'] = .001 * min(1., step/150)
        opt.zero_grad(set_to_none=True)
        batch = h.take(data, idx)
        draws.update(idx[16:].numpy().tobytes())
        logits = h.logits_of(model, batch)
        logits.retain_grad()
        loss, error = objective(logits, batch['ans'], arm)
        max_error = max(max_error, error)
        check(torch.isfinite(loss), 'loss')
        loss.backward()
        check(bool(logits.grad[:16].any()) == (arm == 0), 'bit gradient')
        check(logits.grad[16:].any(), 'graph gradient')
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1., error_if_nonfinite=True)
        opt.step()
        if step % 100 == 0:
            check(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 6_000_000_000, 'Mac RSS')
    cpu = time.process_time() - start
    check(step == 1200 and all(torch.isfinite(p).all() for p in model.parameters()), 'fit')
    model.eval()
    with torch.no_grad():
        logits = torch.cat([h.logits_of(model, h.take(data, j))
                            for j in torch.arange(2464).split(500)])
        check(torch.isfinite(logits).all(), 'logits')
        counts = fit.counts(logits.argmax(-1), data['ans'])
        cross = h.exact(model, data)
        check([cross['bits'], cross['graph']] == [counts[0]/48, counts[1]/2416], 'exact')
    return dict(correct=counts, items=cross['items'], final=digest(model), updates=step,
                graph_draws_sha256=draws.hexdigest(), cpu=cpu, max_joint_ce_error=max_error,
                checked_gradient_steps=step)


def run():
    torch.set_num_interop_threads(1)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    reg = h.ROOT/'research/preregistrations/AX12.md'
    stamp = h.ROOT/'research/stamps/AX12/digicert.tsr'
    ref = h.ROOT/'results/H3E2_fit/run.json'
    old = json.loads(ref.read_text())
    out = dict(registration=sha(reg.read_bytes()), digicert_tsr_sha256=sha(stamp.read_bytes()),
               source=sha(Path(__file__).read_bytes()), reference=sha(ref.read_bytes()),
               seed=221, torch=torch.__version__, domains=['bits', 'graph'])
    check(out['registration'] == '206be01175d85453cb0a1d9528fac111bf301ddcaaff82c086c78e59c092fe8a'
          and out['digicert_tsr_sha256'] == 'fb0fbd6e0a71f20d858bb88f17c78d124af4c4c843bee81fe5fb803cf04d0890', 'verified inputs')
    check(sha(Path(fit.__file__).read_bytes()) == old['source'], 'fit source')
    data = fit.training()
    fit.controls(data)
    pooled, schedule = fit.schedules(221)
    fit.audit_batches(pooled, schedule)
    check((schedule[:, :16] < 48).all() and (schedule[:, 16:] >= 48).all(), 'order')
    out['batches'] = sha(schedule.numpy().tobytes())
    check(out['batches'] == old['balanced']['batches'], 'schedule replay')
    expected = sha(schedule[:, 16:].numpy().tobytes())
    cfg = json.loads((h.ROOT/'configs/h3e1b.json').read_text())
    cfg['size']['HRLR'].update(d=32, ff=64)
    torch.manual_seed(221)
    base = h.M.build('H', len(h.VOCAB), len(h.U.OPS), cfg['size'])
    out['initial'] = digest(base)
    check(out['initial'] == old['initial'], 'initial replay')
    start = time.monotonic()
    signal.alarm(240)
    for arm, name in enumerate(NAMES):
        result = train(base, data, schedule, arm)
        check(result['graph_draws_sha256'] == expected, 'graph draws')
        if arm == 0:
            for key in ('correct', 'items', 'final'):
                check(result[key] == old['balanced'][key], 'joint replay ' + key)
        out[name] = result
        print(name, result['correct'], flush=True)
    signal.alarm(0)
    j, g, q = [out[name]['correct'][1] for name in NAMES]
    out.update(elapsed=time.monotonic()-start, maxrss_mac_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
               controls=dict(oracle=[48, 2416], corrupted=[0, 0], joint_replay=True, graph_identity=True),
               hits=dict(P1=10*g < 7*2416, P2=10*(g-j) >= 2416, P3=10*abs(g-q) < 2416))
    return out


if __name__ == '__main__':
    with Path(sys.argv[1]).open('x') as f:
        print(json.dumps(run(), allow_nan=False, indent=2), file=f)
