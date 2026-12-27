import json,glob,re,os,pickle,collections,hashlib,statistics as st
D='/Users/overlord/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/'
info,seen=pickle.load(open('texts.pkl','rb')); T=json.load(open('../../FAR1/tries.json')); T={x['id']:x for x in T}
h=lambda s: hashlib.md5(s.encode()).hexdigest()[:8]
rows=[]; blobs=collections.defaultdict(lambda: collections.Counter()); shapes=collections.Counter(); allblob={}
for w in ('wf_5b7113e6-5bb','wf_ea8fc2bf-fb2'):
    for f in sorted(glob.glob(D+w+'/agent-*.jsonl')):
        meta=json.load(open(f[:-6]+'.meta.json')); pre=json.load(open(f[:-6]+'.prefix.json'))
        i=None; tools=[]; res=[]; use={}; think={}; models=set(); ts=[]; hand=None; users=[]; texts=[]; stops=[]; errs=0; prompts=[]
        for l in open(f):
            d=json.loads(l); m=d.get('message') or {}; c=m.get('content')
            if d.get('timestamp'): ts.append(d['timestamp'])
            if d.get('isApiErrorMessage') or d.get('error'): errs+=1
            if d['type']=='user' and isinstance(c,str): prompts.append(c)
            if d['type']=='api-request-blob':
                for b in c if isinstance(c,list) else [dict(type='text',text=c)]:
                    if b.get('type')=='text': texts.append(b['text'])
            if d['type']=='assistant':
                models.add(m.get('model')); u=m.get('usage') or {}
                use[m['id']]=max(use.get(m['id'],0),u.get('output_tokens',0)); think[m['id']]=max(think.get(m['id'],0),(u.get('output_tokens_details') or {}).get('thinking_tokens',0)); stops.append(m.get('stop_reason'))
                for b in c:
                    if 'tool_use' in b.get('type',''):
                        tools.append((b['name'],json.dumps(b['input'])[:300])); 
                        if b['name']=='StructuredOutput': hand=b['input']
            if d['type']=='user' and isinstance(c,list):
                for b in c:
                    if b.get('type')=='tool_result': res.append(b['content'] if isinstance(b['content'],str) else ''.join(q.get('text','') for q in b['content']))
                    elif b.get('type')=='text': users.append(b['text'])
        i=re.search(r'/([A-Z]{6})\.txt',prompts[0])[1]
        x=info[i]; full=x['base']+x['add']; bash=[json.loads(t[1])['command'] for t in tools if t[0]=='Bash']
        s=re.sub('[^A-D]','',(hand or {}).get('presses','').upper()); p=x['s']; 
        for c in s: p=x['tabs'][c][p]
        right=bool(s) and len(s)<=12 and p==x['g']
        S=pre['state']
        rows.append(dict(id=i,wf=w,arm=seen[i][2],writer=seen[i][1],t0=min(ts),t1=max(ts),shown=res[0].strip()==full.strip(),tools=[t[0] for t in tools],bash=bash,catok=len(bash)==1 and re.fullmatch(r'cat \S+/q/%s\.txt'%i,bash[0]) is not None,models=sorted(models),effort=S['effortValue'],sysH=S['systemHash'],toolH=S['toolsHash'],agent=meta['agentType'],meta=json.dumps({k:v for k,v in meta.items() if k!='description'},sort_keys=True),prompt=h(prompts[0].replace(i,'ID')),nprompts=len(prompts),tok=sum(use.values()),think=sum(think.values()),calls=len(use),right=right,given=bool(s),n=len(s),presses=s,text=(hand or {}).get('statement','')+' || '+(hand or {}).get('how',''),errs=errs,users=users,stops=stops[-1]))
        norm=[re.sub(r'\d{6,}','N',t.replace(i,'ID').replace(x['add'].strip(),'NOTE')) for t in texts]
        allblob[i]=norm
        for t in norm: blobs[h(t)][seen[i][2]]+=1
json.dump(rows,open('rows.json','w'),indent=0); json.dump(allblob,open('blobs.json','w'))
C=collections.Counter
print('tries',len(rows),'different ids',len({r['id'] for r in rows}))
for k in ('shown','catok','effort','sysH','toolH','agent','meta','prompt','nprompts','errs','stops'): print(k,C(str(r[k]) for r in rows))
print('models',C(str(r['models']) for r in rows)); print('tools',C(str(r['tools']) for r in rows))
print('extra user texts',C(len(r['users']) for r in rows))
for r in rows:
    t=T[r['id']]; 
    if (r['right'],r['tok'],r['arm'],r['given'])!=(t['right'],t['tokens'],t['arm'],t['given']) or r['text']!=t['text']: print('DIFF',r['id'],r['right'],t['right'],r['tok'],t['tokens'],r['text']==t['text'])
for a in ('general','student','laboratory','other','own'):
    z=[r for r in rows if r['arm']==a]; print(a,len(z),'right',sum(r['right'] for r in z),'given',sum(r['given'] for r in z),'tok median',st.median(r['tok'] for r in z),'min',min(r['tok'] for r in z),'max',max(r['tok'] for r in z),'sum',sum(r['tok'] for r in z),'thinking median',st.median(r['think'] for r in z),'calls',C(r['calls'] for r in z))
for w in ('wf_5b7113e6-5bb','wf_ea8fc2bf-fb2'):
    z=sorted((r for r in rows if r['wf']==w),key=lambda r:r['t0']); print(w,z[0]['t0'],max(r['t1'] for r in z),' '.join(r['arm'][:3] for r in z))
print('blobs kinds',len(blobs)); 
for k,v in sorted(blobs.items(),key=lambda x:-sum(x[1].values())):
    t=next(t for q in allblob.values() for t in q if h(t)==k); print(k,dict(v),len(t),repr(t[:110]))
