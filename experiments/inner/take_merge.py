"""python3 take_merge.py FOLDER TASK_OUTPUT : both mergers' answers -> mergers.json, merged.json (first), merged_second.json, union.json; prints the planted controls (as done by hand for INNER3)"""
import json,sys; F,O=sys.argv[1:3]; o=json.load(open(O)); R=o['result'] if isinstance(o,dict) else o; R=json.loads(R) if isinstance(R,str) else R
json.dump(R,open(F+'/mergers.json','w'),ensure_ascii=False,indent=1); K=json.load(open(F+'/mix_key.json')); P={k:v['src'] for k,v in K.items() if v['src'][0]=='P'}; U={}
for n,m in enumerate(R,1):
    seen=[e for l in m['laws'] for e in l['entries']]+[t['entry'] for t in m['thrown_out']]
    print('merger',n,'laws',len(m['laws']),'thrown out',len(m['thrown_out']),'| every entry once:',sorted(seen)==sorted(K),'| planted:',{P[t['entry']]:(t['reason'],t.get('known_number')) for t in m['thrown_out'] if t['entry'] in P},'kept planted:',[P[e] for l in m['laws'] for e in l['entries'] if e in P])
    print('   thrown out besides:',[(t['entry'],t['reason'],t.get('known_number'),K[t['entry']]['rule'][:50]) for t in m['thrown_out'] if t['entry'] not in P]); laws=[]
    for l in m['laws']:
        S=[]
        for s in l['situations']: e,k=s.split('.'); x=K[e]['situations'][int(k)-1]; S.append(dict(id=s,field=x['field'],name=x['name'])); U[s]=S[-1]
        laws.append(dict(id=l['entries'][0],rule=l['rule'],stated=any(K[e]['stated'] for e in l['entries']),near=[k for k in l['near_known'] if k<=137],situations=S))      # known rules above 137 have no old situations among the candidates
    json.dump(dict(laws=laws),open(F+f"/merged{'' if n==1 else '_second'}.json",'w'),ensure_ascii=False,indent=1); print('   situations',sum(len(l['situations']) for l in laws),'| laws with fewer than 3 fields',sum(len({s['field'] for s in l['situations']})<3 for l in laws),'| widely stated',sum(l['stated'] for l in laws))
json.dump(list(U.values()),open(F+'/union.json','w'),ensure_ascii=False,indent=1); print('union',len(U))
