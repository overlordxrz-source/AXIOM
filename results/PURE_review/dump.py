"""python3 -B dump.py : flatten transcripts into results/PURE_review/dump/<wf>/<id>.txt (visible text, thinking if kept, tool calls), and count tokens"""
import json,glob,re,os,collections
B='/Users/overlord/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/'
O='/Users/overlord/Projects/AXIOM/results/PURE_review/dump/'
rows=[]
for wf in ('wf_19cdd14c-05a','wf_b2367e1d-fc9','wf_9a98c2a7-9ff','wf_0f4ac504-357','wf_6904946c-11d','wf_fc8ec36d-82a'):
    os.makedirs(O+wf,exist_ok=True)
    for f in sorted(glob.glob(B+wf+'/agent-*.jsonl')):
        use={};pid=None;out=[];types=collections.Counter();tools=[];models=set();think=0;vis=0;ts=[];stop=[]
        for l in open(f):
            d=json.loads(l);m=d.get('message') or {};c=m.get('content')
            if d.get('timestamp'): ts.append(d['timestamp'])
            types[d['type']]+=1
            if m.get('model'): models.add(m['model'])
            if m.get('usage') and m.get('id'): use.setdefault(m['id'],[]).append(m['usage'])
            if m.get('stop_reason'): stop.append(m['stop_reason'])
            if d['type']=='attachment':
                a=d['attachment'];out.append('[ATT %s] %s'%(a.get('type'),json.dumps(a,ensure_ascii=False)))
            elif isinstance(c,str):
                if d['type']=='user' and not pid:
                    g=re.search(r'/([A-Z]{6})\.txt',c);pid=g and g[1]
                out.append('[%s STR] %s'%(d['type'],c))
            else:
                for b in c or []:
                    if b['type']=='text': vis+=len(b['text']);out.append('[%s TEXT] %s'%(d['type'],b['text']))
                    elif b['type']=='thinking': think+=len(b.get('thinking') or '');out.append('[THINKING %d sig %d] %s'%(len(b.get('thinking') or ''),len(b.get('signature') or ''),b.get('thinking')))
                    elif b['type']=='tool_use': tools.append(b['name']);out.append('[TOOL_USE %s] %s'%(b['name'],json.dumps(b['input'],ensure_ascii=False)))
                    elif b['type']=='tool_result': out.append('[TOOL_RESULT] %s'%(json.dumps(b.get('content'),ensure_ascii=False)[:300]))
                    else: out.append('[%s] %s'%(b['type'],json.dumps(b,ensure_ascii=False)[:500]))
        tok=sum(max(u.get('output_tokens',0) for u in v) for v in use.values())
        last=sum(v[-1].get('output_tokens',0) for v in use.values())
        rows.append(dict(wf=wf,file=os.path.basename(f),id=pid,tok=tok,last=last,msgs=len(use),types=dict(types),tools=tools,models=sorted(models),think=think,vis=vis,stop=stop,t0=ts[0],t1=ts[-1]))
        open(O+wf+'/%s_%s.txt'%(pid,os.path.basename(f)[6:14]),'w').write('\n'.join(out))
json.dump(rows,open(O+'rows.json','w'))
for r in rows: print(r['wf'][3:7],r['id'],r['tok'],r['last'],r['msgs'],r['tools'],r['models'],'think',r['think'],'vis',r['vis'],r['stop'],r['t0'][11:19],r['t1'][11:19])
