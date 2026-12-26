"""KNOWN1, audit of cards that hold. python3 -B audit.py draw CARDS ANSWERS_DIR OUT | score CARDS ANSWERS_DIR OUT    Rule: KNOWN1.md, "an audit fixed before the other batches"
draw: 24 builds that hold, by lot, plus 4 more whose source is swapped for that of another card -> OUT/claims.json, OUT/../audit_key.json; score: reads OUT/verdicts.json (claim, stated, same)"""
import json,random,sys,os
def held(C,A):
    k=json.load(open(C+'/key.json')); L=[]
    for b in range(1,12):
        p=f'{A}/batch_{b}.json'
        if os.path.exists(p): L+=[(a,k['cards'][a['card']]) for a in json.load(open(p)) if a['stated']==a['same']==a['answers']==1 and k['cards'][a['card']]['label'] not in('false','true')]
    return L,k
def result(V,key,n):
    sw=[c for c,v in key.items() if v['swapped']]; caught=sum(V[c]['stated']==0 for c in sw); real=[c for c in key if c not in sw]; up=sum(V[c]['stated']==V[c]['same']==1 for c in real)
    print(f'swapped sources refused {caught} of {len(sw)} ->','counts' if caught>=3 else 'DOES NOT COUNT'); print(f'upheld {up} of {len(real)} (stated {sum(V[c]["stated"] for c in real)}, same {sum(V[c]["same"] for c in real)}); audited number {up/len(real)*n:.0f} of {n}'); return caught>=3,up/len(real)*n
if __name__=='__main__':
    w,C,A,O=sys.argv[1:5]; L,k=held(C,A)
    if w=='draw':
        r=random.Random(20261227); cards={c['card']:c for b in range(1,12) for c in json.load(open(f'{C}/batch_{b}.json'))}; r.shuffle(L); pick=L[:28]; src=[a['source'] for a,_ in pick]; S=src[:]; S[24:28]=[src[i] for i in(0,5,10,15)]
        X=[(a['card'],s,i>=24) for i,((a,_),s) in enumerate(zip(pick,S))]; r.shuffle(X); os.makedirs(O,exist_ok=True); key={};out=[]
        for i,(c,s,sw) in enumerate(X): key[f'A{i+1:02d}']=dict(card=c,swapped=sw); out.append(dict(claim=f'A{i+1:02d}',**{x:cards[c][x] for x in('side_a','side_b','pairs','rule')},address=s.split()[0].rstrip(',:;')))
        json.dump(out,open(O+'/claims.json','w'),indent=1,ensure_ascii=False); json.dump(key,open(C+'/audit_key.json','w')); print('held',len(L),'claims',len(out),'swapped',sum(v['swapped'] for v in key.values()))
    if w=='score': result({v['claim']:v for v in json.load(open(O+'/verdicts.json'))},json.load(open(C+'/audit_key.json')),len(L))
