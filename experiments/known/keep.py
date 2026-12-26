"""keep the answers of a workflow run and look for tool calls.  python3 -B keep.py OUTPUT RUNFOLDER OUT.json"""
import json,glob,sys,collections,os
t=json.load(open(sys.argv[1])); r=t.get('result',t); r=sorted(r,key=lambda x:x['id']); assert not os.path.exists(sys.argv[3]); json.dump(r,open(sys.argv[3],'w'),indent=0,ensure_ascii=False)
c=collections.Counter(); m=collections.Counter()
for f in glob.glob(sys.argv[2]+'/agent-*.jsonl'):
    for l in open(f):
        d=json.loads(l)
        if d.get('type')=='assistant': m[d['message'].get('model')]+=1; c.update(b['name'] for b in d['message'].get('content') or [] if isinstance(b,dict) and b.get('type')=='tool_use')
print('answers',len(r),'empty',sum(not x['text'] for x in r),'tools',dict(c),dict(m))
