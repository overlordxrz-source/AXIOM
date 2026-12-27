import json,glob,sys
B='/Users/overlord/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/'
who=sys.argv[1:]
for f in glob.glob(B+'*/agent-*.jsonl'):
    s=open(f).read(); w=[i for i in who if '/bx/'+i+'/task' in s]
    if not w: continue
    print('#################',w)
    for l in s.splitlines():
        x=json.loads(l); c=(x.get('message') or {}).get('content')
        if x.get('type')!='assistant' or not isinstance(c,list): continue
        for b in c:
            if b.get('type')=='tool_use' and b['name']=='Bash': print('CMD',b['input'].get('command','')); print('--')
            if b.get('type')=='tool_use' and b['name']!='Bash': print('HAND IN',json.dumps(b['input'])[:900])
