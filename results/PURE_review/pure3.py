"""PURE3 rescored from the texts; accounts; paired tests; transcript checks. python3 -B pure3.py"""
import json,glob,os,re,statistics as st
from math import comb
from solve import parse,bfs,follow,fixed,R
B='/Users/overlord/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/wf_bf065ebf-9eb/'
P={os.path.basename(f)[:-4]:parse(f) for f in glob.glob(R+'PURE3/texts/*.txt')}
K={x['id']:x for x in json.load(open(R+'PURE3/key.json'))};Y={y['id']:y for y in json.load(open(R+'PURE3/run.json'))}
old={}
for x in json.load(open(R+'PURE1/key.json')): old.setdefault(x['world'],parse(R+'PURE1/texts/'+x['id']+'.txt'))
print('ids',len(P),len(K),len(Y),'same worlds as PURE1',all(all(P[i][z]==old[K[i]['world']][z] for z in ('T','start','goal','limit')) for i in P))
tr={}
for f in glob.glob(B+'agent-*.jsonl'):
    use={};pid=seen=None;tools=[];think=0;models=set();relay=False;cmd=[];ts=[];sysm=''
    for l in open(f):
        d=json.loads(l);m=d.get('message') or {};c=m.get('content')
        if d.get('timestamp'): ts.append(d['timestamp'])
        if d['type']=='attachment' and d['attachment'].get('type') in('queued_command',): relay=True
        if d['type']=='attachment' and d['attachment'].get('type')=='prompt_snapshot': sysm=str(d['attachment'].get('systemPrompt') or '')
        if isinstance(c,str) and d['type']=='user':
            if c.startswith('[Workflow harness — user request]'): relay=True
            g=re.search(r'/([A-Z]{6})\.txt',c);pid=pid or (g and g[1])
        if m.get('model'): models.add(m['model'])
        if m.get('usage') and m.get('id'): use[m['id']]=max(use.get(m['id'],0),m['usage'].get('output_tokens',0))
        for b in c if isinstance(c,list) else []:
            if b.get('type')=='tool_use': tools.append(b['name']);cmd.append(b['input'].get('command'))
            if b.get('type')=='thinking': think+=len(b.get('thinking') or '')
            if b.get('type')=='tool_result' and seen is None: seen=b['content'] if isinstance(b['content'],str) else ''.join(z.get('text','') for z in b['content'])
    tr[pid]=dict(tok=sum(use.values()),tools=tools,think=think,models=models,relay=relay,t0=min(ts),t1=max(ts),same=seen.strip()==open(R+f'PURE3/texts/{pid}.txt').read().strip(),fast='as quickly as possible' in sysm,cmd=cmd[0])
print('transcripts',len(tr),'text same',all(v['same'] for v in tr.values()),'tools',{tuple(v['tools']) for v in tr.values()},'one cat',all(re.fullmatch(r'cat \S+/%s\.txt'%i,v['cmd']) for i,v in tr.items()),'models',{tuple(v['models']) for v in tr.values()},'thinking kept',sum(v['think'] for v in tr.values()),'relay',sum(v['relay'] for v in tr.values()),'fast prompt',sum(v['fast'] for v in tr.values()),'first',min(v['t0'] for v in tr.values()),'last',max(v['t1'] for v in tr.values()))
for i in sorted(K,key=lambda i:(K[i]['arm'],K[i]['world'])):
    q=P[i];y=Y[i];s=(y['presses'] or '').strip().strip('"').upper();ok=bool(re.fullmatch('[ABCD]+',s)) and len(s)<=q['limit'] and follow(q,s)==q['goal']
    print('##',K[i]['arm'],'w',K[i]['world'],i,'kept',{c:fixed(q,c) for c in 'ABCD'},'right',ok,'agree',ok==y['right'],'tokens',y['tokens'],y['tokens']==tr[i]['tok'],repr(y['presses']),'\n  ',y['how'])
