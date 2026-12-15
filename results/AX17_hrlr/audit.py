"""Independent recount of saved predictions; no training. Run from root."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys
import torch

torch.set_num_threads(1)
torch.set_num_interop_threads(1)
if not __debug__:
    raise RuntimeError('need assertions')
x = json.loads(Path(sys.argv[1]).read_text())
assert sha256(Path('experiments/ax17_hrlr.py').read_bytes()).hexdigest() == x['source']
edges = list(combinations(range(5),2))
ops = ['10234','01432','12340','40123']
y = []
for n in range(1024):
    if n.bit_count() in (4,6):
        continue
    for op in ops:
        out = [0]*10
        for (u,v), b in zip(edges,format(n,'010b')):
            dest = tuple(sorted((int(op[u]),int(op[v]))))
            out[edges.index(dest)] = int(b)
        y.append(bytes(out))
assert len(y) == 2416
pairs = [[i,2412-4*(i//4)+i%4] for i in range(1208)]
assert pairs == x['pairs']
assert sorted(x['seeds']) == ['8221','8222']
for s, info in x['seeds'].items():
    rng = torch.Generator().manual_seed(int(s))
    torch.randint(2464,(1200,32),generator=rng)
    torch.randint(48,(1200,16),generator=rng)
    g = torch.randint(48,2464,(1200,16),generator=rng)
    h = torch.randint(48,2464,(1200,16),generator=torch.Generator().manual_seed(int(s)+10000))
    sched = torch.cat((g,h),1)
    def digest(t):
        return sha256(t.numpy().tobytes()).hexdigest()
    assert digest(g)==info['G'] and digest(h)==info['H']
    for arm in ('list','aligned'):
        a = info[arm]
        assert a['updates']==1200 and a['batches']==digest(sched) and a['covered']==sched.unique().numel()
        raw = bytes.fromhex(a['predictions'])
        assert len(raw)==24160 and max(raw)<5
        pred = [raw[i:i+10] for i in range(0,len(raw),10)]
        good = [p==t for p,t in zip(pred,y)]
        assert good == [b=='1' for v in bytes.fromhex(a['items']) for b in format(v,'08b')]
        counts = dict(correct=sum(good),discordant=sum(good[i]!=good[j] for i,j in pairs),
                      both=sum(good[i] and good[j] for i,j in pairs),
                      complementary=sum(all({u,v}=={0,1} for u,v in zip(pred[i],pred[j])) for i,j in pairs),
                      invalid_labels=sum(b>1 for b in raw), invalid_rows=sum(max(p)>1 for p in pred))
        assert all(a[k]==v for k,v in counts.items())
        print(s,arm,counts, *(f'{a[k]/d*100:.2f}' for k,d in zip(('correct','discordant','complementary','both'),(2416,1208,1208,1208))), a['cpu'],a['covered'])
    delta = [100*(info['aligned'][k]-info['list'][k])/d for k,d in zip(('correct','discordant','both'),(2416,1208,1208))]
    assert info['hits']==dict(P1=delta[0]>=10,P2=delta[1]<=-5,P3=delta[2]>=10)
    print(s, delta, info['hits'])
assert x['hits']=={k:all(v['hits'][k] for v in x['seeds'].values()) for k in ('P1','P2','P3')}
print(x['hits'],x['lengths'],x['size'],x['torch'],x['elapsed'],x['maxrss_mac_bytes'])
