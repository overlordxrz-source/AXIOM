"""AX22: parity-balanced minibatches on the AX20 training support. Training rows only."""
import copy
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import resource
import signal
import subprocess
import sys
import time

import torch
from experiments import ax17_hrlr as old, ax20
from experiments.ax17_hrlr import N, P, ax, check, h, sha

EVEN, ODD = 368, 2048


def schedule(parity, seed):
    """Entire 1200x16 even matrix, then entire odd matrix, from one generator."""
    g = torch.Generator().manual_seed(seed+22000)
    parts = []
    for level, n in ((0, EVEN), (1, ODD)):
        rows = torch.nonzero(parity == level).flatten()      # canonical row order
        check(len(rows) == n, 'stratum size')
        parts.append(rows[torch.randint(n, (1200, 16), generator=g)])
    return torch.cat(parts, 1)


def audit(s, parity):
    check(s.shape == (1200, 32) and s.min() >= 0 and s.max() < N, 'schedule')
    check((parity[s].sum(1) == 16).all(), 'balance')


def strata(pred, ans, parity):
    good = (pred == ans).all(1)
    out = {}
    for level, name in ((0, 'even'), (1, 'odd')):
        sel = parity == level
        out[name] = dict(n=int(sel.sum()), correct=int(good[sel].sum()))
    out['balanced'] = sum(out[k]['correct']/out[k]['n'] for k in ('even', 'odd'))/2
    return out


def excess(err, valid, pairs, ops, weight):
    """Pairs wrong on both sides with valid labels: identical XOR error masks, minus the cell-marginal expectation."""
    cells, skipped = defaultdict(list), 0
    for i, j in pairs:
        if weight[j] < weight[i] or (weight[j] == weight[i] and j < i):
            i, j = j, i
        check(ops[i] == ops[j], 'pair operation')
        if not (any(err[i]) and any(err[j])):
            continue
        if not (valid[i] and valid[j]):
            skipped += 1
            continue
        cells[ops[i], weight[i]].append((tuple(err[i]), tuple(err[j])))
    n = sum(map(len, cells.values()))
    observed, expected = 0, Fraction(0)
    for rows in cells.values():
        left, right = defaultdict(int), defaultdict(int)
        for a, b in rows:
            observed += a == b
            left[a] += 1
            right[b] += 1
        expected += Fraction(sum(c*right.get(m, 0) for m, c in left.items()), len(rows))
    return dict(eligible=n, invalid_excluded=skipped, observed=observed, expected=float(expected),
                excess_pp=100*float(observed-expected)/n if n else None,
                cells=len(cells), singleton_cells=sum(len(v) == 1 for v in cells.values()))


def pair_tables(pred, ans, pairs, ops, weight):
    valid = ((pred == 0) | (pred == 1)).all(1)
    err = (pred != ans).int().tolist()
    return dict(old.score(pred, ans, pairs), both_wrong=int(P)-old.score(pred, ans, pairs)['both']
                - old.score(pred, ans, pairs)['discordant'],
                double_errors=excess(err, valid.tolist(), pairs.tolist(), ops, weight))


def gates(ref, b, c):
    """ref/b/c: {even rate, balanced rate}; b also carries eligible and excess."""
    p4 = 'insufficient' if b['eligible'] < 50 else b['excess'] >= 10
    return dict(P1=b['even']-ref['even'] >= .20, P2=b['balanced']-ref['balanced'] >= .10,
                P3=c['balanced']-b['balanced'] >= .10, P4=p4)


def controls(ans, pairs, parity, ops, weight):
    inv = pair_tables(1-ans, ans, pairs, ops, weight)
    d = inv['double_errors']
    check((inv['correct'], inv['complementary'], d['eligible'], d['observed']) == (0, P, P, P)
          and d['excess_pp'] == 0, 'inverted oracle')
    true = pair_tables(ans, ans, pairs, ops, weight)
    check(true['both'] == P and true['double_errors']['eligible'] == 0, 'oracle')
    bad = pair_tables(torch.full_like(ans, 2), ans, pairs, ops, weight)
    check(bad['complementary'] == 0 and bad['double_errors']['eligible'] == 0
          and bad['double_errors']['invalid_excluded'] == P, 'invalid')
    masks = [tuple(map(int, format(i, '010b'))) for i in range(1, 101)]
    syn_pairs = [(i, 100+i) for i in range(100)]
    def synthetic(right):
        return excess(masks+right, [True]*200, syn_pairs, [0]*200, [4]*100+[6]*100)
    hit, miss = synthetic(masks), synthetic(masks[1:]+masks[:1])
    check(abs(hit['excess_pp']-99) < 1e-9 and hit['eligible'] == 100, 'synthetic match')
    check(miss['observed'] == 0 and abs(miss['excess_pp']+1) < 1e-9, 'synthetic mismatch')
    check(strata(ans, ans, parity)['balanced'] == 1 and strata(1-ans, ans, parity)['balanced'] == 0, 'strata')
    ref, lo = dict(even=.1, balanced=.4), dict(even=.2999, balanced=.4999, eligible=49, excess=99)
    check(gates(ref, dict(even=.31, balanced=.51, eligible=50, excess=10), dict(balanced=.62))
          == dict(P1=True, P2=True, P3=True, P4=True), 'gates pass')
    check(gates(ref, lo, dict(balanced=.59)) == dict(P1=False, P2=False, P3=False, P4='insufficient'), 'gates fail')
    check(gates(ref, dict(lo, eligible=50, excess=9.9), dict(balanced=.59))['P4'] is False, 'P4 miss')
    s = schedule(parity, 8221)
    audit(s, parity)
    broken = s.clone()
    broken[0, 0] = torch.nonzero(parity == 1)[0]
    try:
        audit(broken, parity)
    except ValueError as e:
        check(str(e) == 'balance', 'wrong rejection')
    else:
        raise ValueError('unbalanced schedule accepted')
    return dict(inverted=inv, oracle=true, invalid=bad, synthetic=hit, cyclic=miss, unbalanced_rejected=True)


def run(out):
    start = time.monotonic()
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    subprocess.run(['sh', 'results/AX22/verify.sh'], check=True)
    research = h.ROOT/'research'
    out.update(registration=sha((research/'preregistrations/AX22.md').read_bytes()),
               digicert_tsr_sha256=sha((research/'stamps/AX22/digicert.tsr').read_bytes()),
               sectigo_tsr_sha256=sha((research/'stamps/AX22/sectigo.tsr').read_bytes()),
               source=sha(Path(__file__).read_bytes()), torch=torch.__version__)
    check(out['digicert_tsr_sha256'] == '1226267eab19d6d381cce967e20349ead3d01d35d047a54d043be17f43329abb', 'receipt')
    prior = json.loads((h.ROOT/'results/AX20/attempt2/run.json').read_text())
    ref21 = json.loads((h.ROOT/'results/AX21/run.json').read_text())
    base, pairs = old.inputs()
    arms, _, decoded = ax20.render(base, pairs)
    arms = dict(A=base['aligned'], **arms)
    check(decoded == prior['decoded'] and pairs.tolist() == prior['pairs'], 'AX20 rendering')
    ans = base['list']['ans'][48:]
    one = h.VOCAB.index('b1')
    x = (base['aligned']['st'][48:, 1:11] == one).long()
    parity, weight = x.sum(1) % 2, x.sum(1).tolist()
    presented = (arms['B']['st'][48:, 1:11] == one).long()
    check(torch.equal(presented.sum(1) % 2, parity), 'parity preserved by T')
    ops = base['aligned']['ops'][48:, 0].tolist()
    out['controls'] = controls(ans, pairs, parity, ops, weight)
    size = json.loads((h.ROOT/'configs/h3e1b.json').read_text())['size']
    size['HRLR'].update(d=32, ff=64)
    check(size['HRLR'] == prior['size'], 'shape')
    out.update(size=size['HRLR'], decoded=decoded, seeds={})
    prepared = {}
    for s in (8221, 8222):
        info, models, _ = ax.prepare(s, base['list'], size)
        check(info['initial'] == prior['seeds'][str(s)]['initial'], 'initialization')
        sched = schedule(parity, s)
        audit(sched, parity)
        prepared[str(s)] = (info['initial'], models+[copy.deepcopy(models[0])], sched+48)
    print('controls passed', flush=True)
    for s, (initial, models, sched) in prepared.items():
        info = dict(initial=initial, covered=sched.unique().numel(),
                    schedule=sched.to(torch.int16).numpy().tobytes().hex())
        out['seeds'][s] = info
        for (name, data), model in zip(arms.items(), models, strict=True):
            graphs = h.take(data, torch.arange(48, 2464))
            result = ax.train(model, data, graphs, sched, initial)
            pred = old.predictions(model, graphs)
            physical = ax20.T(pred) if name == 'C' else pred
            summary = ax20.recount(pred, graphs['ans'], physical, ans, pairs, result)
            result.update(physical=summary['physical'], strata=strata(physical, ans, parity),
                          pairs=pair_tables(physical, ans, pairs, ops, weight),
                          predictions=pred.byte().numpy().tobytes().hex(),
                          decoded_predictions=physical.byte().numpy().tobytes().hex())
            info[name] = result
            print(s, name, result['strata'], result['pairs'], round(result['cpu'], 2), flush=True)
        check(len({info[k]['batches'] for k in 'ABC'}) == 1, 'shared schedule')
        r = ref21[s]['B']
        ref = dict(even=r['0']['exact'], balanced=r['balanced'])
        rate = {k: dict(even=info[k]['strata']['even']['correct']/EVEN, balanced=info[k]['strata']['balanced'])
                for k in 'BC'}
        d = info['B']['pairs']['double_errors']
        info['reference_AX21_B'] = ref
        info['hits'] = gates(ref, dict(rate['B'], eligible=d['eligible'], excess=d['excess_pp']), rate['C'])
        print(s, info['hits'], flush=True)
    out['hits'] = {}
    for k in ('P1', 'P2', 'P3', 'P4'):
        v = [i['hits'][k] for i in out['seeds'].values()]
        out['hits'][k] = 'insufficient' if 'insufficient' in v else all(v)
    out.update(elapsed=time.monotonic()-start, maxrss_mac_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    print(out['hits'], round(out['elapsed'], 1), flush=True)


if __name__ == '__main__':
    signal.alarm(360)
    with Path(sys.argv[1]).open('x') as f:
        evidence = {}
        try:
            run(evidence)
        finally:
            print(json.dumps(evidence, indent=2, allow_nan=False), file=f)
    signal.alarm(0)
