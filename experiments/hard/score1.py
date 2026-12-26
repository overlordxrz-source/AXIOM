"""HARD1: collect tries from a workflow folder, look for tool calls, count.  python3 -B score1.py keep RUNFOLDER OUT.json | read FILES..."""
import json,glob,os,re,sys,collections
H=os.path.dirname(os.path.abspath(__file__)); P={p['id']:p for p in json.load(open(H+'/../../results/HARD1/problems.json'))}
if sys.argv[1]=='keep':
    R=[]
    J={}
    for l in open(sys.argv[2]+'/journal.jsonl'):
        d=json.loads(l)
        if d.get('type')=='result': J[d['agentId']]=d.get('result')
    pro={}
    s=open(H+'/../../results/HARD1/tries.js').read(); T=json.loads(s[s.index('const ALL = ')+12:s.index('\nconst want')]); flat=lambda x:re.sub(r'[\s>]+',' ',x).strip(); key={flat(t['prompt']):t['id'] for t in T}
    for f in sorted(glob.glob(sys.argv[2]+'/agent-*.jsonl')):
        tools=[];model=set();tok={};who=None
        for l in open(f):
            d=json.loads(l); m=d.get('message') or {}; c=m.get('content')
            if d.get('type')=='user' and who is None:
                x=c if isinstance(c,str) else ''.join(b.get('text','') for b in c or [] if isinstance(b,dict)); x=flat(x); who=next((i for p,i in key.items() if p in x),None)
            if d.get('type')=='assistant': model.add(m.get('model')); tok[m.get('id')]=(m.get('usage') or {}).get('output_tokens',0); tools+=[b['name'] for b in c or [] if isinstance(b,dict) and b.get('type')=='tool_use']
        a=os.path.basename(f)[6:-6]; t=J.get(a); R.append(dict(id=who,agent=a,model=sorted(map(str,model)),tools=tools,output_tokens=sum(tok.values()),text=t))
    assert not os.path.exists(sys.argv[3]); json.dump(R,open(sys.argv[3],'w'),indent=1); print(len(R),'kept; without a problem',sum(r['id'] is None for r in R))
if sys.argv[1]=='read':
    C=collections.defaultdict(list)
    for f in sys.argv[2:]:
        for r in json.load(open(f)):
            t=str(r['text'] or ''); bad=set(r['tools'])-{'SubagentHandback'}
            if r['id'].endswith('recall'): print(r['id'],'names spin glass or Ising:',bool(re.search(r'spin.?glass|ising',t,re.I)),'| tools',bad or 'none'); continue
            pid,arm=r['id'].rsplit('_',1); g=re.findall(r'ANSWER:\s*\**(-?\d+)\**\s*$',t.strip()); p=P[pid]; g=int(g[-1]) if g else None; ok=g==p['answer']; C[p['stage'],p['size'],arm].append(ok); print(f"{r['id']:24s} said {g} true {p['answer']} plain way {p['greedy']} {'RIGHT' if ok else 'wrong' if g is not None else 'NO ANSWER'} | tokens {r['output_tokens']} | tools {bad or 'none'} {r['model']}")
    for k,v in sorted(C.items()): print(*k,sum(v),'of',len(v))
