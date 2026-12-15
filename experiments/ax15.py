from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json
from experiments.h3e2_fit import h, training, sha


def analyze():
    data = training()
    labels = [(len(x),op) for x in h.U.all_states('graph') if len(x) not in (4,6) for op in h.U.OPS]
    assert len(labels)==2416
    cells = defaultdict(list)
    for i,(n,op) in enumerate(labels):
        assert int(data['ans'][48+i].sum()) == n and int(data['ops'][48+i,0]) == h.OPI[op]
        cells[n,op].append(i)
    def tally(m, ns, ops):
        js = [i for i,(n,op) in enumerate(labels) if n in ns and op in ops]
        return [sum(m[i] for i in js),len(js)]
    def overlap(a,b):
        actual = sum(x*y for x,y in zip(a,b))
        expected = sum(Q(sum(a[i] for i in js)*sum(b[i] for i in js),len(js)) for js in cells.values())
        return [actual,str(expected),float(actual-expected)]
    for k in (0,1):
        m = [k]*2416
        assert overlap(m,m)==[2416*k,str(2416*k),0] and tally(m,range(11),h.U.OPS)==[2416*k,2416]
    source = json.loads(Path('results/AX13_dose/run.json').read_text())['seeds']
    out = {'stamp':sha(Path('research/stamps/AX15/digicert.tsr').read_bytes())}
    for arm in ['repeat','fresh']:
        masks = []
        for seed,s in source.items():
            row = s[arm]
            m = [int(x) for b in bytes.fromhex(row['items']) for x in format(b,'08b')]
            assert len(m)==2416 and sum(m)==row['correct']
            masks.append(m)
            extreme,mid = [tally(m,ns,h.U.OPS) for ns in [(0,1,9,10),(3,5,7)]]
            byop = {op:tally(m,range(11),[op]) for op in h.U.OPS}
            rates = [Q(*v) for v in byop.values()]
            out[seed+arm] = dict(extreme=extreme,mid=mid,byop=byop,
                density={n:tally(m,[n],h.U.OPS) for n in range(11) if n not in (4,6)},
                P1=Q(*extreme)-Q(*mid)>=Q(1,10),gap=float(max(rates)-min(rates)))
            if arm=='fresh':
                out[seed+arm]['P3']=max(rates)-min(rates)>=Q(1,10)
                out[seed+arm]['net']={op:v[0]-out[seed+'repeat']['byop'][op][0] for op,v in byop.items()}
        out[arm]=overlap(*masks)
    out['P2']=out['fresh'][2]>=10
    return out


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('requires assertions')
    print(json.dumps(analyze()))
