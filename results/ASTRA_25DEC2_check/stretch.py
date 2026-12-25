"""Methods that win only along a stretch: compare such a method only with neighbours that win on an open region.  python3 stretch.py"""
import sys; sys.path.insert(0,'results/ASTRA_25DEC2_check'); sys.argv=['maps.py','none']
import maps as M, itertools as it, random
from collections import defaultdict
def run(name,tabs):
    a,b=defaultdict(set),defaultdict(set); n=0
    for T in tabs:
        t=M.table(T); e=M.extreme(T,t); d=[M.dim(x) for x in e]
        if min(d)<1: continue
        n+=1; s=tuple(z for z in M.signature(T,t) if max(d[z[0][0]],d[z[0][1]])==2); a[e].add(s); b[s].add(e)
    print(name,'| every method wins at least on a stretch:',n,'tables,',len(a),'maps | same map, criterion no:',sum(len(x)>1 for x in a.values()),'| criterion yes, other map:',sum(len(x)>1 for x in b.values()))
rows=list(it.product(range(3),repeat=3)); run('3 x 3, costs 0 to 2',it.product(rows,repeat=3))
r=random.Random(8); run('15,000 random 4 x 3, costs 0 to 2',[tuple(tuple(r.randint(0,2) for _ in range(3)) for _ in range(4)) for _ in range(15000)])
