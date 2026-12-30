"""Audit aggregates. Full data used only here for the compatibility check."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys
from run import methods
from tables import panels,threshold


def facts(data,gt):
    n=len(data[0])
    counts=Counter((a,b) for row in data for a,b in permutations(range(n),2)
                   if gt(row[a],row[b]))
    reversals=sum(v*counts[b,a] for (a,b),v in counts.items() if a<b)
    # Transitive closure. No diagonal entry was present initially.
    reach=set(counts)
    for k in range(n):
        reach.update((i,j) for i in range(n) if (i,k) in reach
                     for j in range(n) if (k,j) in reach)
    return any((i,i) in reach for i in range(n)),reversals


def report(path):
    lines=Path(path).read_text().splitlines()
    assert lines[-1]=='PASS'
    tables={}
    stats={}
    for line in lines[:-1]:
        fields=line.split()
        if fields[0]=='table':
            _,name,m,n,digest=fields
            assert name not in tables
            tables[name]=(int(m),int(n),digest)
            continue
        kind,name,scale,b,method,N,hits,early,cost,time=fields
        key=(name,int(scale),int(b),method)
        assert kind=='trial' and key not in stats and N=='1000'
        h,e,c=map(int,(hits,early,cost))
        assert 0<=e<=h<=1000 and e*4+(1000-e)*int(b)<=c<=1000*int(b)-e
        stats[key]=(h,e,c,float(time))
    assert len(tables)==4 and len(stats)==252
    for name,data,gap,digest in panels():
        assert tables[name]==(len(data),len(data[0]),digest)
        for scale in [2,1,4]:
            bad,pairs=facts(data,threshold(gap,scale))
            print(name,scale,'incompatible',bad,'reversals',pairs)
            for b in [16,36,64]:
                hits=[stats[name,scale,b,x][0] for x in methods]
                if not bad:
                    assert max(hits)==0
                print(b,*hits)
    print('Primary cap 36. Per table hits, early, total reads, seconds for 1000 seeds')
    for x in methods:
        v=[stats[name,2,36,x] for name in tables]
        print(x,*v,'means',*[round(sum(col)/4000,6) for col in zip(*v)])
    diffs=[stats[name,2,36,'square'][0]-stats[name,2,36,'scatter'][0] for name in tables]
    total=lambda x:sum(stats[name,2,36,x][0] for name in tables)
    print('653',diffs,sum(d>=100 for d in diffs)>=3 and total('square')>=max(total('rows'),total('columns')))
    print('654',total('target')-total('square'),total('target')-total('square')>=200)
    print('PASS')


if __name__=='__main__':
    report(sys.argv[1])
