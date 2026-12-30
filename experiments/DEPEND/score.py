"""Use independent judgements only after the predictions were committed."""
from pathlib import Path
from collections import Counter
import json,sys

def evaluate(predictions,labels):
    ref={}
    for line in Path(labels).read_text().splitlines():
        key,status,why=line.split('\t')
        assert key not in ref and status in {'F','U','V'} and why
        ref[key]=status
    lines=Path(predictions).read_text().splitlines()
    assert lines[-1].startswith('PASS 110 ')
    rows=[json.loads(line) for line in lines[:-1]]
    dev=[r for r in rows if r[2]=='dev']
    test=[r for r in rows if r[2]!='dev']
    assert len(dev)==48 and len(test)==62 and len(set((a[0],a[1]) for a in rows))==110
    assert {r[3] for r in test}==set(ref) and len(ref)==42
    unique={}
    for r in test:
        assert r[5:]==unique.setdefault(r[3],r)[5:]
    print('dev',Counter(r[5] for r in dev),'with params',Counter(r[5] for r in dev if r[4]))
    for r in dev:
        if r[:2]==[13160,5412]:
            print('changing x in development',r[5],'masked',r[8])
    for name,pool in [('records',test),('windows',list(unique.values()))]:
        print(name,len(pool),'reader',Counter(ref[r[3]] for r in pool))
        score={}
        for policy,j in [('freeze','F'),('refuse','U'),('nearby',7),('binding',6),('evidence',5),('masked',8)]:
            hist=Counter((r[j] if isinstance(j,int) else j,ref[r[3]]) for r in pool)
            score[policy]=(hist['F','F'],hist['F','V']+hist['F','U'],hist['V','V'],hist['V','U']+hist['V','F'])
            print(policy,score[policy],sorted(hist.items()))
    f,b,v,_=score['evidence']
    print('gate',f>=2 and b==0 and f>score['binding'][0] and b<=score['binding'][1] and v>=1)
    for r in unique.values():
        if r[5]!='U' or ref[r[3]]=='F':
            print('case',r[:6],ref[r[3]])
    print('PASS')

if __name__=='__main__':
    evaluate(*sys.argv[1:])
