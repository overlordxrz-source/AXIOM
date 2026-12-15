"""AX17 HRLR only. Run as a module with a new output filename."""
from collections import Counter
import json
from pathlib import Path
import resource
import signal
import sys
import time

import torch
from experiments import ax13_dose as ax
from experiments.h3e2_orbit import decode
from experiments.h3e2_fit import check, h, sha, training

N, P = 2416, 1208


def gates(a, b):
    return dict(P1=10*(b['correct']-a['correct']) >= N,
                P2=20*(a['discordant']-b['discordant']) >= P,
                P3=10*(b['both']-a['both']) >= P)


def validate(pairs, keys, ans):
    check(len(pairs) == P and sorted(pairs.flatten().tolist()) == list(range(N)), 'partition')
    for i, j in pairs.tolist():
        x, op = keys[i]
        check(keys[j] == (frozenset(h.U.PAIRS)-x, op), 'mismatched complement')
        check(torch.equal(ans[i], 1-ans[j]), 'output complement')


def inputs():
    original = training()
    st = original['st'].clone()
    keys = []
    for i in range(48, 2464):
        row = st[i].tolist()
        tokens = [h.VOCAB[k] for k in row if k != h.PAD]
        x = decode(tokens)
        check(len(tokens) == 3+3*len(x) <= h.M.MAXLEN and row == h._ids(tokens), 'list length')
        op = list(h.U.OPS)[int(original['ops'][i, 0])]
        check(original['olen'][i] == 1 and original['ops'][i].tolist() == [h.OPI[op], -1, -1], 'op')
        keys.append((x, op))
        g = h.U.OPS[op]
        y = {tuple(sorted((g[u], g[v]))) for u, v in x}
        check(original['ans'][i].tolist() == [int(e in y) for e in h.U.PAIRS], 'labels')
        seq = ['graph'] + ['b1' if e in x else 'b0' for e in h.U.PAIRS] + ['end']
        check(len(seq) == 12 <= h.M.MAXLEN, 'aligned length')
        st[i] = torch.tensor(h._ids(seq))
        decoded = [h.VOCAB[k] for k in st[i].tolist()]
        check(decoded == seq + ['<pad>']*(h.M.MAXLEN-12) and
              {e for e,t in zip(h.U.PAIRS, decoded[1:11]) if t == 'b1'} == x, 'aligned decode')
    lookup = {k:i for i,k in enumerate(keys)}
    check(len(lookup) == N, 'keys')
    partners = [lookup[frozenset(h.U.PAIRS)-x, op] for x, op in keys]
    pairs = torch.tensor([(i,j) for i,j in enumerate(partners) if i < j])
    ans = original['ans'][48:]
    validate(pairs, keys, ans)
    l, r = pairs.T
    check((st[48+l, 1:11] != st[48+r, 1:11]).all(), 'aligned complement')
    bad = pairs.clone()
    bad[:2, 1] = bad[:2, 1].flip(0)
    try:
        validate(bad, keys, ans)
    except ValueError as exc:
        check(str(exc) == 'mismatched complement', 'wrong rejection')
    else:
        raise ValueError('accepted wrong pairs')
    return dict(list=original, aligned=dict(original, st=st)), pairs


def score(pred, ans, pairs):
    check(pred.shape == ans.shape == (N, 10), 'score shape')
    l, r = pairs.T
    good = (pred == ans).all(1)
    valid = (pred == 0) | (pred == 1)
    comp = (valid[l] & valid[r] & (pred[l] == 1-pred[r])).all(1)
    counts = dict(correct=int(good.sum()), discordant=int((good[l] ^ good[r]).sum()),
                  complementary=int(comp.sum()), both=int((good[l] & good[r]).sum()),
                  invalid_labels=int((~valid).sum()), invalid_rows=int((~valid.all(1)).sum()))
    check(counts['correct'] == counts['discordant'] + 2*counts['both'], 'partition count')
    return counts


def controls(ans, pairs):
    corrupt = ans.clone()
    corrupt[pairs[:, 0], 0] ^= 1
    invalid = torch.zeros_like(ans)
    invalid[pairs[:, 0]] = 2
    invalid[pairs[:, 1]] = -1
    tests = {}
    for name, pred, expected in [('oracle', ans, (N,0,P,P,0,0)),
                                 ('constant', torch.zeros_like(ans), (4,4,0,0,0,0)),
                                 ('one_side', corrupt, (P,P,0,0,0,0)),
                                 ('invalid', invalid, (0,0,0,0,N*10,N))]:
        tests[name] = score(pred, ans, pairs)
        check(tuple(tests[name].values()) == expected, name)
    return dict(**tests, mismatched_rejected=True)


@torch.no_grad()
def predictions(model, graphs):
    model.eval()
    logits = torch.cat([h.logits_of(model, h.take(graphs,j)) for j in torch.arange(N).split(500)])
    check(torch.isfinite(logits).all(), 'nonfinite logits')
    return logits.argmax(-1)


def run():
    start = time.monotonic()
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    reg, dc, sc = [sha((h.ROOT/'research'/path).read_bytes()) for path in
                   ['preregistrations/AX17.md', 'stamps/AX17/digicert.tsr', 'stamps/AX17/sectigo.tsr']]
    check(reg == '72b1fec8d2eb1d0c1e4889a931da19ce9c780b6f07bd0e00cab87901c5226b39'
          and dc == '823ab6c1b02c0e389bc0c5fd911f94cf026c1ce359abf459f98a7c8bf683d6b5'
          and sc == '8f3185feadb92adabbb0ee0d92c7747c41ba3cbc46314a3ac471927152b019ea', 'registration')
    arms, pairs = inputs()
    ans = arms['list']['ans'][48:]
    size = json.loads((h.ROOT/'configs/h3e1b.json').read_text())['size']
    size['HRLR'].update(d=32, ff=64)
    out = dict(registration=reg, digicert_tsr_sha256=dc, sectigo_tsr_sha256=sc,
               source=sha(Path(__file__).read_bytes()), torch=torch.__version__, size=size['HRLR'],
               lengths={k:Counter((v['st'][48:] != h.PAD).sum(1).tolist()) for k,v in arms.items()},
               pairs=pairs.tolist(), controls=controls(ans, pairs), seeds={})
    prepared = {s:ax.prepare(s, arms['list'], size) for s in (8221,8222)}
    print('controls passed', reg, dc, flush=True)
    for seed, (info, models, (_, fresh)) in prepared.items():
        for (name, data), model in zip(arms.items(), models, strict=True):
            graphs = h.take(data, torch.arange(48,2464))
            result = ax.train(model, data, graphs, fresh, info['initial'])
            pred = predictions(model, graphs)
            counts = score(pred, ans, pairs)
            mask = ''.join(format(b,'08b') for b in bytes.fromhex(result['items']))
            check(mask == ''.join(str(int(p == y)) for p,y in zip(pred.tolist(),ans.tolist())), 'mask')
            check(result['correct'] == counts['correct'], 'exact')
            result.update(counts, predictions=pred.byte().numpy().tobytes().hex(),
                          rates={k:counts[k]/(N if k=='correct' else P) for k in
                                 ('correct','discordant','complementary','both')})
            info[name] = result
            print(seed, name, counts, result['cpu'], flush=True)
        info['hits'] = gates(info['list'],info['aligned'])
        out['seeds'][seed] = info
    out['hits'] = {k:all(v['hits'][k] for v in out['seeds'].values()) for k in ('P1','P2','P3')}
    out.update(elapsed=time.monotonic()-start, maxrss_mac_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    print(out['hits'], out['elapsed'], flush=True)
    return out


if __name__ == '__main__':
    signal.alarm(300)
    with Path(sys.argv[1]).open('x') as f:
        print(json.dumps(run(), indent=2, allow_nan=False), file=f)
    signal.alarm(0)
