"""Frozen AX6 paired analysis, rejecting incomplete evidence."""
import json
from pathlib import Path
from statistics import mean


def score(rows):
    seeds = (221, 222, 223)
    modes = ('off', 'full', 'detach')
    cells = [(i,m) for i in range(2) for m in modes]
    data = {(r['seed'], r['step'], (r['fixed'], r['mode'])): r for r in rows if 'fixed' in r}
    if (rows[-1] != {'complete': True} or sum('fixed' in r for r in rows) != 36
            or set(data) != {(s,t,k) for s in seeds for t in (600,1200) for k in cells}):
        raise ValueError('grid')
    for s in seeds:
        for t in (600,1200):
            if len({data[s,t,k]['batches'] for k in cells}) != 1:
                raise ValueError('unpaired')
    domains = ('bits','graph')
    def values(k, split='val', ds=domains, t=1200):
        return [mean(data[s,t,k][split][d] for d in ds) for s in seeds]
    for k in cells:
        for t in (600,1200):
            for split in ('train','val'):
                for d in domains:
                    v = values(k,split,[d],t)
                    if not all(0 <= x <= 1 for x in v):
                        raise ValueError('accuracy')
                    print(k,t,split,d,v,mean(v))
    def diff(a,b):
        return [i-j for i,j in zip(a,b)]
    def effect(k,l):
        v = diff(values(k),values(l))
        print(k,l,v,mean(v))
        return v
    f = [effect((i,'full'),(i,'off')) for i in range(2)]
    d = [effect((i,'detach'),(i,'full')) for i in range(2)]
    scale = {m:effect((1,m),(0,m)) for m in modes}
    interaction = diff(d[1],d[0])
    print('interaction',interaction,mean(interaction))
    gate = mean(values((0,'off'),'train')) >= .70
    floor = max(mean(values(k,'val',[dom])) for k in cells for dom in domains) < .05
    print('P1',gate,'floor',floor,'P2-5', 'scored' if gate and not floor else 'descriptive',
          mean(f[0]) <= -.03, mean(d[0]) >= .03, mean(scale['full']) >= .03, mean(interaction) <= -.03)


if __name__ == '__main__':
    root = Path('results/H3E2_orbit')
    if (root/'rss.log').read_text().splitlines()[-1:] != ['exit 0'] or (root/'stderr.log').stat().st_size:
        raise ValueError('inspect watchdog or stderr')
    score(list(map(json.loads,(root/'run.jsonl').read_text().splitlines())))
