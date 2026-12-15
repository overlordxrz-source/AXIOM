"""Read signed AX18 forecasts unchanged, verify prediction masks row by row."""
from experiments.ax18_predict import u, json, sha256, Path, bits, brier


def score():
    root = Path('results/AX18')
    raw = (root/'forecasts.json').read_bytes()
    assert sha256(raw).hexdigest()=='7290e6c7303e08d02ecd1361a96453762b27404a3e86f35163f7f344f5b29827'
    f = json.loads(raw)
    stamp=sha256(Path('research/stamps/AX18/digicert.tsr').read_bytes()).hexdigest()
    assert f.pop('stamp')==stamp
    data=json.loads(Path('results/AX17_hrlr/run.json').read_text())
    rows = [(x,g) for x in u.all_states('graph') if len(x) not in (4,6) for g in u.OPS]
    loc = {item:i for i,item in enumerate(rows)}
    assert len(rows)==len(loc)==2416
    assert data['pairs']==[[i,2415-i//4*4-3+i%4] for i in range(1208)]
    targets = [bytes(u.canonical('graph',u.apply_op('graph',x,g))) for x,g in rows]
    report = {'stamp':stamp,'forecast':sha256(raw).hexdigest(),'arms':{}}
    for arm in ('list','aligned'):
        for seed in ('8221','8222'):
            d=data['seeds'][seed][arm]
            p=bytes.fromhex(d['predictions'])
            y=bits(d['items'])
            assert len(p)==24160 and sum(y)==d['correct']
            assert y==[int(t==p[i*10:i*10+10]) for i,t in enumerate(targets)]
            assert brier(y,y)==0 and brier(y,[1-v for v in y])==1
            errors={k:brier(v['p'],y) for k,v in f.items()}
            report['arms'][arm+seed]=dict(hits=sum(y),rows=len(y),brier=errors,
                delta=errors['base']-errors['aut'],fine_minus_aut=errors['joint']-errors['aut'])
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('requires assertions')
    score()
