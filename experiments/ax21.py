"""Recount parity strata without fitting."""
import hashlib, json
from pathlib import Path
from collections import Counter
from axiom.universe import ops as u


def main():
    base = json.loads(Path('results/AX17_hrlr/run.json').read_text())
    run = json.loads(Path('results/AX20/attempt2/run.json').read_text())
    rows = [(x,g) for x in u.all_states('graph') if len(x) not in (4,6) for g in u.OPS]
    index = {k:i for i,k in enumerate(rows)}
    E = frozenset(u.PAIRS)
    pairs = [[i,index[E-x,g]] for i,(x,g) in enumerate(rows) if i<index[E-x,g]]
    assert pairs==base['pairs']==run['pairs'] and len(pairs)==1208
    def output(x,g):
        p=u.OPS[g]
        result = {tuple(sorted((p[a],p[b]))) for a,b in x}
        return bytes(int(e in result) for e in u.PAIRS)
    truth=[output(x,g) for x,g in rows]
    odd=[len(x)%2 for x,g in rows]
    shortcut=[output(x if len(x)%2 else E-x,g) for x,g in rows]
    reverse=[bytes(1-v for v in y) for y in shortcut]
    assert sum(odd)==2048 and len(rows)==2416
    assert all(output(E-(E-x if len(x)%2 else x),g)==v for (x,g),v in zip(rows,shortcut))
    assert [int(a==b) for a,b in zip(shortcut,truth)]==odd
    assert [int(a!=b) for a,b in zip(reverse,truth)]==odd
    def stats(pred):
        assert len(pred)==len(rows) and all(len(v)==10 and max(v)<=1 for v in pred)
        result={}
        for level in (0,1):
            ids = [i for i,o in enumerate(odd) if o==level]
            hist=Counter(sum(a!=b for a,b in zip(pred[i],truth[i])) for i in ids)
            result[level]=dict(n=len(ids),correct=hist[0],exact=hist[0]/len(ids),
                errors=dict(sorted(hist.items())), error_rate=sum(k*v for k,v in hist.items())/(10*len(ids)),
                shortcut=sum(pred[i]==shortcut[i] for i in ids),reverse=sum(pred[i]==reverse[i] for i in ids))
        result['balanced']=(result[0]['exact']+result[1]['exact'])/2
        return result
    assert stats(truth)['balanced']==1 and stats(reverse)['balanced']==stats(shortcut)['balanced']==.5
    assert stats(truth[1:]+truth[:1])['balanced']<1
    out={'stamp':hashlib.sha256(Path('research/stamps/AX21/digicert.tsr').read_bytes()).hexdigest()}
    for seed,rec in run['seeds'].items():
        s={}
        for arm in 'ABC':
            source=base['seeds'][seed]['aligned'] if arm=='A' else rec[arm]
            raw=bytes.fromhex(source['predictions' if arm=='A' else 'decoded_predictions'])
            pred=[raw[i:i+10] for i in range(0,len(raw),10)]
            s[arm]=stats(pred)
            assert sum(s[arm][j]['correct'] for j in (0,1))==source['correct']
            mask=''.join(f'{b:08b}' for b in bytes.fromhex(source['items']))
            assert mask==''.join(str(int(p==y)) for p,y in zip(pred,truth))
        a,b=s['A'],s['B']
        s['hits']=[b[1]['exact']-b[0]['exact']>=.30, 2*b[0]['shortcut']>=b[0]['n'],
                   a[1]['exact']-b[1]['exact']>=.05]
        out[seed]=s
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('requires assertions')
    main()
