import json,re,os,subprocess,collections,glob,sys
sys.path.insert(0,'scripts')
def git(*a): return subprocess.run(["git",*a],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout
rows=[json.loads(l) for l in open('research/EXPERIMENTS.jsonl',encoding='utf-8') if l.strip()]
# first commit time of each file
first={}
cur=None
for l in git("log","--reverse","--format=@%ct %H","--name-only","--diff-filter=A").split("\n"):
    if l.startswith("@"): cur=l[1:].split()
    elif l and l not in first: first[l]=(int(cur[0]),cur[1])
byname={}
for d in rows:
    byname[d['id'].upper()]=d['id']
FORB=re.compile(r"REVIEW_LOOP_DESIGN\.md|SEAL\.md|LIVE2")
names=sorted([n for n in byname if len(n)>=3 and re.search(r"[A-Z]",n)],key=len,reverse=True)
rx=re.compile(r"(?<![A-Za-z0-9_])("+"|".join(map(re.escape,names))+r")(?![A-Za-z0-9])")
def ment(t): return {byname[m] for m in rx.findall(t)}
born={}
owner=collections.defaultdict(list)
mds=[f for f in git("ls-files","*.md").split("\n") if f and not FORB.search(f)]
for d in rows:
    for f in mds:
        b=os.path.basename(f)[:-3].upper().replace("REVIEW_","")
        if b==d['id'].upper() or f==d['file'] or f==d.get('review') or f"/{d['id'].upper()}/" in f.upper() and f.endswith("READING.md"):
            owner[d['id']].append(f)
    t=[first[f][0] for f in owner[d['id']] if f in first]
    if t: born[d['id']]=min(t)
cases=[]
for d in rows:
    x=d['id']; reg=f"research/preregistrations/{x}.md"
    if reg not in first: continue
    t0=git("show",f"{first[reg][1]}:{reg}")
    named=ment(t0)
    late=set()
    for f in owner[x]:
        late|=ment(open(f,encoding='utf-8',errors='ignore').read())
    old=lambda y: y!=x and y in born and born[y]<born[x]-600
    late={y for y in late-named if old(y)}
    near=set()
    m=re.search(r"Nearest tried:(.*)$",t0,re.M|re.I)
    if m: near={y for y in ment(m[1]) if old(y)}
    lines=[l for l in t0.split("\n") if l.strip() and not re.search("Nearest tried",l,re.I)]
    q=rx.sub("", " ".join(lines[:3]))[:700]
    cases.append(dict(id=x,t=born[x],q=q,late=sorted(late),near=sorted(near)))
json.dump(dict(cases=cases,born=born),open(sys.argv[1],'w'))
print(len(rows),len(born),len(cases),'late cases',sum(bool(c['late']) for c in cases),sum(len(c['late']) for c in cases),'near',sum(bool(c['near']) for c in cases))
for c in cases[-12:]: print(c['id'],c['late'],c['near'],c['q'][:120])
