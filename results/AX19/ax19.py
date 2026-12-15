"""AX19: two paired training interventions, only st changes from AX17."""
import json
from pathlib import Path
import resource
import signal
import sys
import time

import torch
from experiments import ax17_hrlr as old
from experiments.ax17_hrlr import N, P, ax, check, decode, h, sha

ORDER = (3, 8, 1, 6, 9, 0, 7, 4, 2, 5)
INVERSE = tuple(ORDER.index(i) for i in range(10))


def gates(original, aligned, shared, scrambled, both):
    return dict(P1=10*(shared-original) >= N, P2=20*abs(scrambled-aligned) <= N,
                P3=5*(scrambled-shared) >= N, P4=20*both >= 17*P)


def binary(row, inverse=INVERSE):
    tokens = [h.VOCAB[t] for t in row]
    bits = tokens[1:11]
    check(set(bits) <= {'b0', 'b1'} and row == h._ids(['graph', *bits, 'end']), 'format')
    return frozenset(e for e, j in zip(h.U.PAIRS, inverse, strict=True) if bits[j] == 'b1')


def edges(row):
    return decode([h.VOCAB[t] for t in row if t != h.PAD])


def identity(x, expected, data, i):
    check(x == expected, 'graph mismatch')
    op = list(h.U.OPS)[(i-48) % 4]
    check(data['ops'][i].tolist() == [h.OPI[op], -1, -1] and data['olen'][i] == 1, 'operation')
    g = h.U.OPS[op]
    target = {tuple(sorted((g[u], g[v]))) for u, v in x}
    check(data['ans'][i].tolist() == [int(e in target) for e in h.U.PAIRS], 'target')


def render(base):
    original = base['list']
    shared = original['st'].clone()
    scrambled = base['aligned']['st'].clone()
    check(list(h.U.OPS)[0] == 's', 'first operation')
    shared[48:] = original['st'][48::4].repeat_interleave(4, dim=0)
    scrambled[48:, 1:11] = scrambled[48:, [j+1 for j in ORDER]]
    check(torch.equal((shared != h.PAD).sum(1), (original['st'] != h.PAD).sum(1)), 'length')
    arms = {'shared-list': dict(original, st=shared), 'scrambled': dict(original, st=scrambled)}
    stats = {}
    for name, data in arms.items():
        rows = data['st'][48:]
        count = len(rows.unique(dim=0))
        check(len(rows) == N and count == 604, 'states')
        parser = edges if name == 'shared-list' else binary
        for i, row in enumerate(rows.tolist(), 48):
            identity(parser(row), edges(original['st'][i].tolist()), data, i)
        stats[name] = dict(identities=len(rows), distinct=count, states_sha256=sha(rows.numpy().tobytes()))
    # A non-invariant witness is needed: empty and complete graphs survive any order.
    i = next(i for i in range(48, 48+N) if not torch.equal(scrambled[i], base['aligned']['st'][i]))
    row = scrambled[i].tolist()
    damaged = row.copy()
    damaged[1] = h.VOCAB.index('b0' if h.VOCAB[row[1]] == 'b1' else 'b1')
    for name, x in [('one_bit', binary(damaged)), ('wrong_order', binary(row, range(10)))]:
        try:
            identity(x, edges(original['st'][i].tolist()), original, i)
        except ValueError as exc:
            check(str(exc) == 'graph mismatch', 'wrong rejection')
            stats[name+'_rejected_at'] = i-48
        else:
            raise ValueError('accepted '+name)
    return arms, stats


def run(out):
    start = time.monotonic()
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    paths = ['preregistrations/AX19.md', 'stamps/AX19/digicert.tsr', 'stamps/AX19/sectigo.tsr',
             'stamps/AX17_manifest.sha256']
    hashes = [sha((h.ROOT/'research'/p).read_bytes()) for p in paths]
    check(hashes == ['2297c26955bf0d40ffb4c3b03aab31b07361144b184c075ad53e63ebfb4d8115',
                     '9198e22743cc964f12ead048ff7efe7ee783209a08993bf59641c218fd216cc4',
                     'd01967f887bd789a4aed8101a20bc0323bb0bf6b15e09b4496d1960ce8a9f5ee',
                     '27c4ff85df79622e75e78722f4b903372487e0755b7e15b67f16b6448b065b8f'], 'receipts')
    for line in (h.ROOT/'research'/paths[-1]).read_text().splitlines():
        digest, path = line.split()
        check(sha((h.ROOT/path).read_bytes()) == digest, path)
    ref = json.loads((h.ROOT/'results/AX17_hrlr/run.json').read_text())
    base, pairs = old.inputs()
    arms, decoded = render(base)
    ans = base['list']['ans'][48:]
    controls = old.controls(ans, pairs)
    size = json.loads((h.ROOT/'configs/h3e1b.json').read_text())['size']
    size['HRLR'].update(d=32, ff=64)
    check(controls == ref['controls'] and pairs.tolist() == ref['pairs'], 'AX17 controls')
    check(torch.__version__ == ref['torch'] and size['HRLR'] == ref['size'], 'configuration')
    out.update(registration=hashes[0], digicert_tsr_sha256=hashes[1], sectigo_tsr_sha256=hashes[2],
               ax17_manifest=hashes[3], source=sha(Path(__file__).read_bytes()), torch=torch.__version__,
               size=size['HRLR'], order=ORDER, inverse=INVERSE, decoded=decoded, controls=controls,
               pairs=pairs.tolist(), seeds={})
    prepared = {str(s): ax.prepare(s, base['list'], size) for s in (8221, 8222)}
    for s, (info, _, (_, fresh)) in prepared.items():
        prior = ref['seeds'][s]
        check(all(info[k] == prior[k] for k in ('initial', 'G', 'H')), 'seed mismatch')
        check(sha(fresh.numpy().tobytes()) == prior['list']['batches'] == prior['aligned']['batches'], 'schedule')
        out['seeds'][s] = info
    print('controls and digests passed', hashes, decoded, flush=True)
    for s, (info, models, (_, fresh)) in prepared.items():
        prior = ref['seeds'][s]
        for (name, data), model in zip(arms.items(), models, strict=True):
            graphs = h.take(data, torch.arange(48, 2464))
            result = ax.train(model, data, graphs, fresh, info['initial'])
            pred = old.predictions(model, graphs)
            counts = old.score(pred, ans, pairs)
            mask = ''.join(format(b, '08b') for b in bytes.fromhex(result['items']))
            check(mask == ''.join(str(int(p == y)) for p,y in zip(pred.tolist(),ans.tolist())), 'mask')
            check(result['correct'] == counts['correct'] and result['batches'] == prior['list']['batches'], 'fit')
            result.update(counts, predictions=pred.byte().numpy().tobytes().hex(),
                          rates={k:counts[k]/(N if k=='correct' else P) for k in
                                 ('correct','discordant','complementary','both')})
            info[name] = result
            print(s, name, counts, result['cpu'], flush=True)
        a, b = prior['list']['correct'], prior['aligned']['correct']
        c, d = info['shared-list']['correct'], info['scrambled']['correct']
        info['delta_pp'] = dict(shared_minus_list=100*(c-a)/N, scrambled_minus_aligned=100*(d-b)/N,
                                scrambled_minus_shared=100*(d-c)/N)
        info['hits'] = gates(a, b, c, d, info['scrambled']['both'])
    out['hits'] = {k:all(v['hits'][k] for v in out['seeds'].values()) for k in ('P1','P2','P3','P4')}
    out.update(elapsed=time.monotonic()-start, maxrss_mac_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    print(out['hits'], out['elapsed'], flush=True)


if __name__ == '__main__':
    signal.alarm(300)
    with Path(sys.argv[1]).open('x') as f:
        evidence = {}
        try:
            run(evidence)
        finally:
            print(json.dumps(evidence, indent=2, allow_nan=False), file=f)
    signal.alarm(0)
