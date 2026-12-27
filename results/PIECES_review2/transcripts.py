"""which text did each solver get in front of the puzzle, which model, when. Prints counts and times only."""
import json,glob,re,collections
R='/Users/overlord/Projects/AXIOM/'; B='/Users/overlord/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/'
ids={}
for n,f in dict(form_no_notes='results/BOXES/form.json',habit_spoiled='results/SEEK1/habit_spoiled.json',habit='results/SEEK1/habit.json',pointer='results/SEEK1/pointer.json',form='results/BOXES/hint.json').items():
    for t in json.load(open(R+f))['tries']: ids[t['id']]=(n,t['m'])
for t in json.load(open(R+'results/BOXES/key_clean.json'))['tries']:
    if t['arm']=='two_with': ids[t['id']]=('nothing',t['m'])
PH="discovered the relationship between those pieces"
rows=collections.defaultdict(list)
for f in glob.glob(B+'*/agent-*.jsonl'):
    s=open(f).read(); L=[json.loads(l) for l in s.splitlines()]
    m=re.search(r'/bx/([A-Z]{6})/task',s)
    if not m or m[1] not in ids: continue
    mods={(x.get('message') or {}).get('model') for x in L if x.get('type')=='assistant'}
    ts=[x['timestamp'] for x in L if x.get('timestamp')]
    pre=0; first=[]
    for x in L:
        if x.get('type')=='assistant': break
        c=(x.get('message') or {}).get('content') or x.get('attachment') or ''
        first.append(len(json.dumps(c))); 
    tools=collections.Counter(b['name'] for x in L for b in ((x.get('message') or {}).get('content') if isinstance((x.get('message') or {}).get('content'),list) else []) if isinstance(b,dict) and b.get('type') in('tool_use','server_tool_use'))
    ver={x.get('version') for x in L if x.get('version')}
    rows[ids[m[1]][0]].append((ids[m[1]][1],m[1],f.split('/')[-2],sorted(map(str,mods)),ts[0][:19],ts[-1][11:19],PH in s, s.count(PH),first,dict(tools),ver))
for k,v in rows.items():
    print('==',k,len(v))
    for r in sorted(v,key=lambda r:r[0]): print('  ',*r)
