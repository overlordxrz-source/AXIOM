"""Reads lines written by origin.py. python3 experiments/ding2/origin_read.py what FILE ...   (exploratory tables; the registered reader is a program of its own)
  trace   per transition: how often the strongest wave of the read-out table before the first direct question is the strongest wave of the answers at the end, against always saying the most frequent winner
  edits   what removing or exchanging the strongest wave does to the winner"""
import re,sys,math,collections as C
LINE=re.compile(r'ORIGIN start (\d+) weights (\S+) memory (\S+) transition (\S+) edit (\S+) split (\d+) luck (\d+) cap (\d+) \| pupdates (\d+) plow (\S+) v (\S+) \| t10 (\S+) t50 (\S+) t80 (\S+) jump (\S+) end (\S+) \| seen95 (\S+) unseen_then (\S+) \| left (\S+) \| trace (\d+)(?: \(([^)]*)\))? \| waves (\S+)')
def rows(files):
    for f in files:
        for l in open(f):
            m=LINE.match(l)
            if m:
                n=lambda z:None if z=='none' else int(z); w={int(a.split(':')[0]):float(a.split(':')[1]) for a in m[22].split(',')}
                yield dict(s=int(m[1]),W=m[2],M=m[3],tr=m[4],ed=m[5],sp=int(m[6]),lu=int(m[7]),cap=int(m[8]),pu=int(m[9]),v=float(m[11]),t10=n(m[12]),t50=n(m[13]),t80=n(m[14]),t95=n(m[15]),end=float(m[16]),seen=n(m[17]),trace=int(m[20]),w=w,win=max(w,key=w.get))
if __name__=='__main__':
    R=list(rows(sys.argv[2:]))
    if sys.argv[1]=='trace':
        G=C.defaultdict(list)
        for r in R:
            if r['ed']=='-' and r['W']==r['M'] or r['M']=='0': G[r['W'][0],r['tr']].append(r)
        for k,g in sorted(G.items()):
            c=C.Counter(r['win'] for r in g); print('kind %s transition %-5s: trace is the winner in %d of %d; the most frequent winner (%d) %d; winners %s'%(*k,sum(r['trace']==r['win'] for r in g),len(g),*c.most_common(1)[0],dict(c.most_common())))
    if sys.argv[1]=='edits':
        B={(r['s'],r['W'],r['tr']):r for r in R if r['ed']=='-' and r['W']==r['M']}
        for ed in sorted({r['ed'] for r in R}-{'-'}):
            for r in R:
                if r['ed']!=ed: continue
                b=B.get((r['s'],r['W'],r['tr'])); o=b['win'] if b else None; print('%-8s start %d trace %d | unedited winner %s share %.2f, after the edit %.2f | winner now %d (%.2f) | wave 13: %.2f | time %s -> %s'%(ed,r['s'],r['trace'],o,b['w'][o] if b else 0,r['w'].get(o,0),r['win'],r['w'][r['win']],r['w'].get(13,0),b['t95'] if b else '?',r['t95']))
