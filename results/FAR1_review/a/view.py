import json,glob,re,collections,hashlib
D='/Users/overlord/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/'
arm={r['id']:r['arm'] for r in json.load(open('rows.json'))}
h=lambda s: hashlib.md5(s.encode()).hexdigest()[:8]
att=collections.defaultdict(collections.Counter); ex={}; sysp=collections.Counter(); types=collections.defaultdict(collections.Counter)
for w in ('wf_5b7113e6-5bb','wf_ea8fc2bf-fb2'):
    for f in glob.glob(D+w+'/agent-*.jsonl'):
        L=[json.loads(l) for l in open(f)]
        i=re.search(r'/([A-Z]{6})\.txt',L[0]['message']['content'])[1]; a=arm[i]
        for d in L:
            types[d['type']][a]+=1
            if d['type']=='attachment':
                t=d['attachment']; s=json.dumps({k:v for k,v in t.items()},sort_keys=True).replace(i,'ID')
                k=(t['type'],h(s)); att[k][a]+=1; ex[k]=s
for k,v in types.items(): print(k,dict(v))
for k,v in sorted(att.items(),key=lambda x:(x[0][0],-sum(x[1].values()))):
    print(k,dict(v),len(ex[k])) if sum(v.values())>5 or k[0]!='total_tokens_reminder' else None
B=json.load(open('blobs.json')); any_=next(iter(B.values())); allt='\n'.join(any_)+'\n'+'\n'.join(v for k,v in ex.items() if k[0]=='prompt_snapshot')
for wd in ('AXIOM','pendul','mixture','invariant','conserv','hidden','puzzle','HRLR','linear','affine','eigen','normal mode','representation','analog','cross-domain','CLAUDE.md','coordinates','research','Do not use','update'):
    z=[m.start() for m in re.finditer(re.escape(wd),allt)]; print(wd,len(z),[allt[max(0,q-50):q+50].replace('\n',' ') for q in z[:2]])
open('blob_view.txt','w').write('\n=====\n'.join(any_)); open('system_prompt.txt','w').write(next(v for k,v in ex.items() if k[0]=='prompt_snapshot'))
