import json,glob,re,collections
D='/Users/overlord/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/'
N=json.load(open('../../FAR1/notes.json'))
for w,s in (('wf_554f15ec-aee','identical'),('wf_f85a3830-3ff','unlike')):
    for f in sorted(glob.glob(D+w+'/agent-*.jsonl')):
        L=[json.loads(l) for l in open(f)]; pr=[d['message']['content'] for d in L if d['type']=='user' and isinstance(d['message']['content'],str)]
        tools=[]; hand=None; models=set(); seen=[]; other=[]
        for d in L:
            c=(d.get('message') or {}).get('content')
            if d['type']=='assistant':
                models.add(d['message'].get('model'))
                for b in c:
                    if 'tool_use' in b.get('type',''): tools.append(b['name']); hand=b['input'] if b['name']=='StructuredOutput' else hand
            if d['type']=='api-request-blob':
                for b in c if isinstance(c,list) else [dict(text=c)]: seen.append(b.get('text') or '')
            if d['type']=='user' and isinstance(c,list): other+= [b.get('text') for b in c if b.get('type')=='text']
        v=[i for i,t in enumerate(N['writers']) if any(t[:40] in q for q in pr)]; allt='\n'.join(seen+other)+chr(10).join(pr)
        m={k:(hand or {}).get(k)==N[s][v[0]].get(k) for k in N[s][v[0]]} if v else None
        print(w,s,'voice',[x+1 for x in v],'tools',tools,models,'prompts',len(pr),'other user text',len(other),'equal to notes.json',m)
        print('   words in view:',{k:len(re.findall(k,allt)) for k in ('button','mixture','puzzle','modulo','HRLR','AXIOM','hidden structure','Vagalinski','update')}, L[0].get('timestamp'))
    print(pr[0][-1900:]); print()
