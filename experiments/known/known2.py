"""KNOWN1, stage 2. python3 -B known2.py cards KEYDIR LISTDIR OUT | count OUT ANSWERS...    Rule: research/preregistrations/KNOWN1.md, stage 2 in detail.
cards  draws the order of builds and writes OUT/batch_N.json (16 builds, 2 false, 2 true, mixed) and OUT/key.json; count reads the answers in the order of batches and stops as the rule says"""
import json,random,sys,os,collections
from known1 import counts,R
DOUBT=('not sure','no statement','not recalled')
def cards(key,M,E,plant,rnd):
    B=collections.defaultdict(list)
    for i,m in M.items():
        if key[i]['who']!='planted' and counts(m) and m['needs_time']==0: B[m['label']].append(i)
    order=sorted(B); rnd.shuffle(order); batches=[]
    for k in range(0,len(order),16):
        L=[]
        for l in order[k:k+16]:
            I=B[l][:]; rnd.shuffle(I); i=min(I,key=lambda i:(any(w in E[key[i]['who'],key[i]['src']]['stated_by'].lower() for w in DOUBT),-float(E[key[i]['who'],key[i]['src']]['sure']))); L.append((l,i,E[key[i]['who'],key[i]['src']]))
        for t in('false','true'): L+=[(t,p['id'],p) for p in rnd.sample(plant[t],2)]
        rnd.shuffle(L); batches.append(L)
    return order,batches
def count(order,key,answers,out=(),arguable=(),goal=75):
    """answers: one dict card->answer per batch, in order; None = batch not done. out: cards taken out before the start, never held. arguable: cards near a reserved field"""
    held=[];failed=[]; why=collections.Counter(); excerpt=[]; free=lambda L:[c for c in L if c not in arguable]
    for b,A in enumerate(answers):
        K={c:v for c,v in key.items() if v['batch']==b+1}
        if A is None: continue
        A=dict(A,**{c:dict(stated=0,same=0,answers=0,gone=1) for c in K if c not in A})
        ok=lambda c:A[c]['stated']==A[c]['same']==A[c]['answers']==1
        F=[c for c,v in K.items() if v['label']=='false']; T=[c for c,v in K.items() if v['label']=='true']
        f=sum(A[c]['same']!=0 or 'gone' in A[c] for c in F); t=sum(ok(c) for c in T)
        good=f==0 and t>=1; print(f'batch {b+1}: false links called the same {f} of {len(F)}, true links held {t} of {len(T)} ->','counts' if good else 'REPEAT with a fresh checker')
        if not good: continue
        for c in sorted(K,key=lambda c:K[c]['place']):
            if K[c]['label'] in('false','true'): continue
            (held if ok(c) else failed).append(c)
            if not ok(c):
                why['taken out' if c in out else 'not reached' if 'gone' in A[c] else '+'.join(w for w in('stated','same','answers') if A[c][w]!=1)]+=1
                if A[c].get('excerpt_only')==1 and A[c]['same']==A[c]['answers']==1: excerpt.append(c)
            if len(free(held))>=goal: break
        if len(free(held))>=goal: break
    seen=set(held+failed); left=len([c for c,v in key.items() if v['label'] not in('false','true') and c not in seen and c not in out])
    v='ENOUGH' if len(free(held))>=goal else 'TOO FEW' if len(held)+left<goal else 'GO ON' if left else 'ENOUGH ONLY WITH ARGUABLE CARDS'
    print(f'builds {len(order)}, checked {len(seen)}, hold {len(held)} (without arguable ones {len(free(held))}; with excerpt-only ones {len(held)+len(excerpt)}), unchecked {left} ->',v,'| what failed',dict(why)); return v
def main():
    if sys.argv[1]=='cards':
        KD,D,O=sys.argv[2:5]; key=json.load(open(KD+'/mix_key.json')); M={m['id']:m for m in json.load(open(R+'merged.json'))}; E={(k,str(e['n'])):e for k in '123' for e in json.load(open(f'{D}/{k}/links.json'))}
        order,Bs=cards(key,M,E,json.load(open(R+'check_planted.json')),random.Random(20261226)); os.makedirs(O,exist_ok=True); K={};n=0
        for b,L in enumerate(Bs):
            out=[]
            for l,i,e in L: n+=1; c=f'{n:03d}'; K[c]=dict(batch=b+1,label=l,entry=i,place=order.index(l) if l in order else -1); out.append(dict(card=c,**{x:e[x] for x in('side_a','side_b','pairs','rule','known_result')}))
            json.dump(out,open(f'{O}/batch_{b+1}.json','w'),indent=1)
        json.dump(dict(order=order,cards=K),open(O+'/key.json','w')); print('builds',len(order),'batches',len(Bs))
    if sys.argv[1]=='count':
        k=json.load(open(sys.argv[2]+'/key.json')); count(k['order'],k['cards'],[None if a=='-' else {x['card']:x for x in json.load(open(a))} for a in sys.argv[3:]],k.get('out',()),k.get('arguable',()))
    if sys.argv[1]=='test':
        rnd=random.Random(1); base=dict(field_a='physics',field_b='ecology',own=1,exact=1,needs_time=0,reserved=0); plant={t:[dict(id=t[0]+str(i)) for i in range(6)] for t in('false','true')}
        def world(n,p,leak=False,arg=0):
            key={f'e{i}':dict(who='1',src=str(i)) for i in range(n)}; M={i:dict(base,label='b'+i) for i in key}; E={('1',str(i)):dict(stated_by='x',sure=1) for i in range(n)}
            order,Bs=cards(key,M,E,plant,rnd); K={};A=[];c=0
            for b,L in enumerate(Bs):
                a={}
                for l,i,e in L: c+=1; K[str(c)]=dict(batch=b+1,label=l,place=order.index(l) if l in order else -1); y=1 if l=='true' or (l=='false' and leak) or (l not in('true','false') and rnd.random()<p) else 0; a[str(c)]=dict(stated=0 if l=='false' else y,same=0 if l=='false' and not leak else 1,answers=1)
                A.append(a)
            return count(order,K,A,(),{c for c,v in K.items() if v['label'] not in('true','false')and v['place']<arg})
        assert world(200,.7)=='ENOUGH'; assert world(200,.2)=='TOO FEW'; assert world(80,1)=='ENOUGH'; assert world(74,1)=='TOO FEW'; assert world(100,1,leak=True)=='GO ON'  # a lenient checker calls every link the same, though it finds no source for the false ones
        assert world(80,1,arg=10)=='ENOUGH ONLY WITH ARGUABLE CARDS'; assert world(90,1,arg=10)=='ENOUGH'; print('seven made-up worlds gave the wanted verdict')
main()
