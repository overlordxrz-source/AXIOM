import sys,math,statistics as st,collections as C
G=C.defaultdict(dict); PU={}
for f in sys.argv[1:]:
    for l in open(f):
        if l.startswith('ORIGIN start'):
            p=l.split(); d=lambda k:p[p.index(k)+1]; s=int(d('start')); G[d('weights')+','+d('memory')+','+d('transition')][s]=(None if d('jump')=='none' else int(d('jump')),int(d('pupdates')),int(d('cap')))
for k,q in sorted(G.items()):
    t=[(a or c) for a,b,c in q.values()]; ch=[(a or c)+.191*b for a,b,c in q.values()]
    print('%-14s n %2d geo %5.0f median %5.0f reached %2d | charged geo %5.0f | pupdates %.0f | %s'%(k,len(t),2**st.mean(map(math.log2,t)),st.median(t),sum(a is not None for a,b,c in q.values()),2**st.mean(map(math.log2,ch)),st.mean(b for a,b,c in q.values()),' '.join(str(a) for a,b,c in q.values())))
