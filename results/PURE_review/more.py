import json,re,glob,os,random,statistics as st
from math import comb
from solve import parse,bfs,follow,fixed,R
B='/Users/overlord/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/'
P={};K={};Y={}
for d in ('PURE1','PURE2'):
    for f in glob.glob(R+d+'/texts/*.txt'): P[os.path.basename(f)[:-4]]=parse(f)
    for x in json.load(open(R+d+'/key.json')): K[x['id']]=x
    for y in json.load(open(R+d+'/run.json')): Y[y['id']]=y
print('ids in both runs unique',len(P),len(K),len(Y))
# 1 text the solver saw = text in the repository ; command exact ; tokens equal
rows=json.load(open('dump/rows.json')); bad=0
for r in rows:
    if r['wf'] not in ('wf_19cdd14c-05a','wf_b2367e1d-fc9'): continue
    d='PURE1' if r['wf'].startswith('wf_19') else 'PURE2'
    seen=None;cmd=None
    for l in open(B+r['wf']+'/'+r['file']):
        j=json.loads(l);c=(j.get('message') or {}).get('content')
        for b in c if isinstance(c,list) else []:
            if b.get('type')=='tool_use' and b['name']=='Bash': cmd=b['input']['command']
            if b.get('type')=='tool_result' and seen is None: seen=b['content'] if isinstance(b['content'],str) else ''.join(z.get('text','') for z in b['content'])
    same=seen.strip()==open(f'{R}{d}/texts/{r["id"]}.txt').read().strip()
    okc=bool(re.fullmatch(r'cat /private/tmp/\S+/pr2?/%s\.txt'%r['id'],cmd)); okt=r['tok']==Y[r['id']]['tokens']
    if not(same and okc and okt and r['tools'][0]=='Bash' and r['tools'].count('Bash')==1): bad+=1;print('MISMATCH',r['id'],same,okc,okt,len(seen),cmd,r['tools'])
print('mismatches',bad)
# 2 link sentences true?
for i,k in K.items():
    if k['arm']!='link': continue
    q=P[i];m=re.search(r'x = a \+ (\d+)b and y = a \+ (\d+)b.*Buttons (\w) and (\w) change only x.*Buttons (\w) and (\w) change only y',q['tail'],re.S)
    kx,ky=int(m[1]),int(m[2]); print('link w',k['world'],'true on all entries:',all(ky in fixed(q,c) for c in (m[3],m[4])) and all(kx in fixed(q,c) for c in (m[5],m[6])))
# 3 random 12-press sequences that pass through the goal
rnd=random.Random(5)
for i,k in sorted(K.items(),key=lambda z:z[1]['world']):
    if k['arm']!='nothing': continue
    q=P[i];h=0
    for _ in range(100000):
        s=q['start']
        for _ in range(12):
            s=q['T'][rnd.choice('ABCD')][s]
            if s==q['goal']: h+=1;break
    print('w',k['world'],'random 12 presses pass the goal: %.4f'%(h/1e5))
# 4 single look-ups stated in the accounts, images: "A gives (..)" etc from start, predecessors "A(x,y)" / "A from (x,y)"
def arms(a): return sorted((k['world'],i) for i,k in K.items() if k['arm']==a)
tot=wrong=0
for a in ('nothing','look','farplacebo','far','far_translate','placebo_translate','own'):
    for w,i in arms(a):
        q=P[i];h=Y[i]['how'];s=q['start'];g=q['goal'];im=[];pre=[]
        for m in re.finditer(r'\b([ABCD])(?:=|\s?->|\s(?:gives|to|under)\s?|\s)\(?(\d+),\s?(\d+)\)?',h): im.append((m[1],(int(m[2]),int(m[3])),m[0]))
        for m in re.finditer(r'\(?(\d+),\s?(\d+)\)?\s(?:under|via|by)\s([ABCD])\b(?: or ([ABCD]))?',h):
            for c in (m[3],m[4]):
                if c: im.append((c,(int(m[1]),int(m[2])),m[0]))
        for m in re.finditer(r'\b([ABCD])(?:\s?:|\sfrom|\sat)?\s?\(?(\d+),\s?(\d+)\)?',h): im.append((m[1],(int(m[2]),int(m[3])),m[0]))
        seen=set()
        for c,v,t in im:
            if (c,v) in seen: continue
            seen.add((c,v)); ok=q['T'][c][s]==v or q['T'][c][v]==g
            tot+=1
            if not ok: wrong+=1;print('CHECK',a,'w',w,t,'| image of start is',q['T'][c][s],'; that place leads to',q['T'][c][v],'goal',g)
print('statements',tot,'not an image of the start nor a predecessor of the goal',wrong)
