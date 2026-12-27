"""are the task texts of all arms byte for byte the same but for the added sentence; what differs in what the tool put in front between the two days; owner's message in any try of 26 December"""
import json,glob,re,difflib,os
R='/Users/overlord/Projects/AXIOM/'; S='/private/tmp/claude-501/s/723110316957/scratchpad/bx/'; B='/Users/overlord/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/'
KC=json.load(open(R+'results/BOXES/key_clean.json')); base={t['m']:t['id'] for t in KC['tries'] if t['arm']=='two_with'}
def txt(i): return open(S+i+'/task.txt').read().replace(i,'X')
for n,f in dict(habit_spoiled='results/SEEK1/habit_spoiled.json',habit='results/SEEK1/habit.json',pointer='results/SEEK1/pointer.json',form='results/BOXES/hint.json',form_no_notes='results/BOXES/form.json').items():
    ex=set(); ok=0
    for t in json.load(open(R+f))['tries']:
        a,b=txt(base[t['m']]),txt(t['id'])
        if n=='form_no_notes': a=a.split('\n\nOn a shelf lie')[0]
        ok+=b.startswith(a); ex.add(b[len(a):])
    print(n,'same text before the sentence in',ok,'of 8; added:',ex)
def pre(i):
    for f in glob.glob(B+'*/agent-*.jsonl'):
        s=open(f).read()
        if f'/bx/{i}/task' in s:
            out=[]
            for l in s.splitlines():
                x=json.loads(l)
                if x.get('type')=='assistant': break
                out.append(json.dumps((x.get('message') or {}).get('content') or x.get('attachment') or '',ensure_ascii=False))
            return out
def show(i,j):
    a,b=pre(i),pre(j); print('--',i,j,len(a),len(b))
    for u,v in zip(a,b):
        u,v=u.replace(i,'X'),v.replace(j,'X')
        if u!=v:
            for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,u,v,autojunk=False).get_opcodes() if len(u)<6000 else [('long',0,0,0,0)]:
                if tag=='long':
                    k=next(z for z in range(min(len(u),len(v))) if u[z]!=v[z]); e=next(z for z in range(1,min(len(u),len(v))) if u[-z]!=v[-z]); print('   long part differs:',repr(u[max(0,k-40):len(u)-e+20][:260]),'->',repr(v[max(0,k-40):len(v)-e+20][:420]))
                elif tag!='equal': print('   ',tag,repr(u[i1:i2][:200]),'->',repr(v[j1:j2][:200]))
show('IKQSZY','OEWXRA'); show('OEWXRA','AHNCZL'); show('AHNCZL','WPNZYJ')
n=h=0
for f in glob.glob(B+'*/agent-*.jsonl'):
    s=open(f).read()
    if re.search(r'/bx/[A-Z]{6}/task',s):
        t=re.search(r'"timestamp":"(2026-12-2\d)T(\d\d)',s)
        first=[json.loads(l).get('timestamp','') for l in s.splitlines()[-1:]][0]
        if first<'2026-12-27T12': n+=1; h+="discovered the relationship between those pieces" in s
print('tries of the machines on 26 December:',n,'with the message:',h)
