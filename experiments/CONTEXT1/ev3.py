import json,sys,os,collections,subprocess
sys.path.insert(0,'scripts'); import recall as R
D=json.load(open(sys.argv[1])); born=D['born']; part=int(sys.argv[2]); cases=[c for c in D['cases'] if c['late'] or c['near']][part::4]
reg={}; cur=None
for l in R.git("log","--reverse","--format=@%H","--name-only","--diff-filter=A").split("\n"):
    if l.startswith("@"): cur=l[1:]
    elif l and l not in reg: reg[l]=cur
p=subprocess.Popen(["git","cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE); memo={}
def blob(r):
    if r not in memo:
        p.stdin.write((r+"\n").encode()); p.stdin.flush(); h=p.stdout.readline().decode()
        memo[r]='' if h.strip().endswith("missing") else p.stdout.read(int(h.split()[2])+1)[:-1].decode('utf-8','ignore')
    return memo[r]
rows=R.experiments(); out=[]
for c in cases:
    com=reg[f"research/preregistrations/{c['id']}.md"]+"^:"
    w=R.connect.Work([d for d in rows if born.get(d['id'],9e18)<c['t']-600],lambda f:blob(com+f),R.STOP)
    a=w.nearest(c['q']); o=w.by_index(c['q'])
    for k in('late','near'):
        for y in c[k]: out.append((k,c['id'],y,o.index(y) if y in o else 999,a.index(y) if y in a else 999,w.rows[y]['status']))
json.dump(out,open(f"{sys.argv[1]}.{part}",'w'))
