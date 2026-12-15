"""AX20: parity recoding of AX17 aligned graph training rows."""
import subprocess
import json
from pathlib import Path
import resource
import signal
import sys
import time

import torch
from experiments import ax17_hrlr as old
from experiments.ax17_hrlr import N, P, ax, check, h, sha


def gates(a, b, c, comp):
    return dict(P1=10*(a-b)>=3*N, P2=20*c>=17*N, P3=10*(c-b)>=3*N, P4=2*comp>=P)


def T(x):
    # Invalid predictions stay invalid, never reduce arbitrary labels mod two.
    valid = ((x == 0) | (x == 1)).all(1, keepdim=True)
    return torch.where(valid & (x.sum(1, keepdim=True)%2 == 1), 1-x, x)


def digest(x):
    return sha(x.contiguous().numpy().tobytes())


def render(base, pairs):
    a = base['aligned']
    st, ans = a['st'].clone(), a['ans'].clone()
    y = a['ans'][48:]
    zero, one = map(h.VOCAB.index, ('b0','b1'))
    x = (st[48:,1:11] == one).long()
    z = T(x)
    st[48:,1:11] = torch.where(z.bool(), one, zero)
    ans[48:] = T(y)
    left, right = pairs.T
    for u in (x,y):
        check(torch.equal(T(T(u)),u) and torch.equal(T(1-u),1-T(u)), 'involution/complement')
        check(torch.equal(T(u)[left],1-T(u)[right]), 'partners')
    ix = torch.arange(N)
    ix[left], ix[right] = right, left
    ix = torch.where(x.sum(1)%2 == 1, ix, torch.arange(N))
    check(torch.equal(ix[ix], torch.arange(N)), 'bijection')
    check(torch.equal(st[48:],a['st'][48+ix]) and torch.equal(ans[48:],y[ix]), 'marginals')
    check(all(torch.equal(a[k][48:], a[k][48+ix]) for k in ('ops','olen')), 'operations')
    distinct = len(st[48:].unique(dim=0))
    check(distinct == 604, 'states')
    def action(target):
        for i, row in enumerate(z.tolist()):
            op = list(h.U.OPS)[i%4]
            check(a['ops'][48+i].tolist() == [h.OPI[op],-1,-1], 'operation order')
            g = h.U.OPS[op]
            edges = {tuple(sorted((g[u],g[v]))) for (u,v), bit in zip(h.U.PAIRS,row,strict=True) if bit}
            check(target[i].tolist() == [int(e in edges) for e in h.U.PAIRS], 'target')
    action(ans[48:])
    bad = ans[48:].clone()
    bad[0,0] ^= 1
    try:
        action(bad)
    except ValueError as e:
        check(str(e)=='target','wrong rejection')
    else:
        raise ValueError('accepted corrupt target')
    arms = dict(B=dict(a,st=st), C=dict(a,st=st,ans=ans))
    stats = dict(distinct=distinct, identities=N, corrupted_target_rejected=True,
                 moved=int((ix!=torch.arange(N)).sum()), bijection=digest(ix),
                 hashes={k:{f:digest(v[f][48:]) for f in ('st','ans','ops','olen')}
                         for k,v in dict(A=a,**arms).items()})
    return arms, ix, stats


def recount(raw, target, decoded, physical, pairs, result):
    counts = old.score(raw,target,pairs)
    scores = old.score(decoded,physical,pairs)
    check(counts == scores, 'raw vs decoded')
    for pred, y in ((raw,target),(decoded,physical)):
        mask = ''.join(format(b,'08b') for b in bytes.fromhex(result['items']))
        check(mask == ''.join(str(int(p==t)) for p,t in zip(pred.tolist(),y.tolist())), 'mask')
    check(result['correct']==counts['correct'], 'exact count')
    return dict(raw=counts, physical=scores, graph_exact=scores['correct']/N)


def run(out):
    start = time.monotonic()
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    subprocess.run(['sh','results/AX20/verify.sh'],check=True)
    paths = ['preregistrations/AX20.md', 'stamps/AX20/digicert.tsr', 'stamps/AX20/sectigo.tsr',
             'stamps/AX17_manifest.sha256']
    hashes = [sha((h.ROOT/'research'/p).read_bytes()) for p in paths]
    check(hashes == ['4d7f50c03633ba1a48fa2fa6813e884858bd9d7b86f7ca08751a8c099cc03d6a',
                     '74f27cc3cf0aed37b7cfc4d6a2ca391d9d9229599f1af1dc34c765e7b69244fd',
                     '60f0b216ae00a657e49ca28ba7399444976060a03661b8b89bad29e115327ad7',
                     '27c4ff85df79622e75e78722f4b903372487e0755b7e15b67f16b6448b065b8f'], 'receipts')
    for line in (h.ROOT/'research'/paths[-1]).read_text().splitlines():
        expected, path = line.split()
        check(sha((h.ROOT/path).read_bytes()) == expected, path)
    ref = json.loads((h.ROOT/'results/AX17_hrlr/run.json').read_text())
    base, pairs = old.inputs()
    arms, ix, decoded = render(base, pairs)
    ans = base['list']['ans'][48:]
    controls = old.controls(ans, pairs)
    size = json.loads((h.ROOT/'configs/h3e1b.json').read_text())['size']
    size['HRLR'].update(d=32, ff=64)
    check(controls == ref['controls'] and pairs.tolist() == ref['pairs'], 'AX17 controls')
    check(torch.__version__ == ref['torch'] and size['HRLR'] == ref['size'], 'configuration')
    out.update(registration=hashes[0], digicert_tsr_sha256=hashes[1], sectigo_tsr_sha256=hashes[2],
               ax17_manifest=hashes[3], source=sha(Path(__file__).read_bytes()), torch=torch.__version__,
               size=size['HRLR'], decoded=decoded, controls=controls,
               pairs=pairs.tolist(), seeds={})
    prepared = {str(s): ax.prepare(s, base['list'], size) for s in (8221, 8222)}
    for s, (info, _, (_, fresh)) in prepared.items():
        prior = ref['seeds'][s]
        check(all(info[k] == prior[k] for k in ('initial', 'G', 'H')), 'seed mismatch')
        check(sha(fresh.numpy().tobytes()) == prior['list']['batches'] == prior['aligned']['batches'], 'schedule')
        aligned = prior['aligned']
        pred = torch.tensor(list(bytes.fromhex(aligned['predictions']))).reshape(N,10)
        summary = recount(pred,ans,pred,ans,pairs,aligned)
        check(all(aligned[k]==v for k,v in summary['physical'].items()), 'reference counts')
        info['A'] = dict(summary, final=aligned['final'], items=aligned['items'])
        mapped = 48+ix[fresh-48]
        for k in ('st','ans','ops','olen'):
            check(torch.equal(arms['C'][k][mapped],base['aligned'][k][fresh]), 'schedule identity')
        info['identity'] = dict(steps=len(fresh), rows=fresh.numel(), mapped=digest(mapped))
        out['seeds'][s] = info
    for name, pred in [('oracle',T(ans)), ('constant',torch.zeros_like(ans)),
                       ('invalid',torch.full_like(ans,2))]:
        check(old.score(T(pred),ans,pairs)==controls[name], 'decoder '+name)
    print('controls and digests passed', hashes, decoded, flush=True)
    for s, (info, models, (_, fresh)) in prepared.items():
        prior = ref['seeds'][s]
        for (name, data), model in zip(arms.items(), models, strict=True):
            graphs = h.take(data, torch.arange(48, 2464))
            result = ax.train(model, data, graphs, fresh, info['initial'])
            pred = old.predictions(model, graphs)
            physical = T(pred) if name=='C' else pred
            summary = recount(pred,graphs['ans'],physical,ans,pairs,result)
            check(result['batches']==prior['aligned']['batches'], 'batches')
            result.update(summary, predictions=pred.byte().numpy().tobytes().hex(),
                          decoded_predictions=physical.byte().numpy().tobytes().hex())
            info[name] = result
            print(s,name,summary,result['cpu'],flush=True)
        a,b,c = prior['aligned']['correct'],info['B']['correct'],info['C']['correct']
        info['delta_pp'] = dict(A_minus_B=100*(a-b)/N,C_minus_B=100*(c-b)/N)
        info['hits'] = gates(a,b,c,info['B']['physical']['complementary'])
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
