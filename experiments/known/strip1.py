"""STRIP1: is the bare build, written by the solver itself, a good address for partners from other fields?   Rule: research/preregistrations/STRIP1.md
python3 -B strip1.py make | second WRITTEN.json | grade ANSWERS1.json ANSWERS2.json | score GRADES... | power"""
import json,random,sys,os,collections,math,re
H=os.path.dirname(os.path.abspath(__file__)); R=H+'/../../results/KNOWN1/'; O=H+'/../../results/STRIP1/'
from recall1 import pool
ARMS=('D1','D2','build','reworded','ourrule')
def tail(n,k,adj=0): return sum(math.comb(n,i) for i in range(k,n+1))/2**n if n else 1.0
def lines(a,keep=3):
    """NUMBER | first | second | third; also as "1. first | second", "1. [field] | first", and with the call's own wrapper around it"""
    D={}; a=re.sub(r'^\s*SubagentHandback\(\{\s*message:\s*["`\']','',str(a)); a=re.sub(r'["`\']\s*\}\)\s*$','',a).replace('\\n','\n')
    for l in a.splitlines():
        m=re.match(r'\s*\|?\s*(\d+)\s*(?:\.?\s*\||[.:)])\s*(.*)$',l)
        if m:
            x=[y.strip() for y in re.sub(r'^\[[^\]]*\]\s*\|\s*' if keep==3 else r'^\[[^\]]*\]\s*\|?\s*','',m[2].strip().strip('|').strip()).split('|')]   # names keep a field written before them
            if any(x): D[int(m[1])]=(D.get(int(m[1]),[])+x if keep==3 else x)[:keep]      # some calls write one line per name (found by the reviewer; until then the last line replaced the others)
    return D
NAME="For each one name up to three situations from OTHER fields that have exactly the same mathematical form, the closest first. Name the field and the kind of thing meant, in at most fifteen words each. The field in square brackets is the one to avoid. Do not solve anything, do not use any tool, answer from memory. If you know none, write \"none\". Reply only with one line per number, in this form:\nNUMBER | first | second | third\n\n"
ASK={'situation':"Below are %d situations from different fields. They have nothing to do with each other. "+NAME,'text':"Below are %d short descriptions of situations. They have nothing to do with each other. "+NAME,
 'build':"Below are %d situations from different fields. They have nothing to do with each other. For a catalogue, write for each one how it is built: what kinds of things there are, what acts on what, and how, as exactly as you can, in at most 30 words. Use no word that belongs to this or to any other field, no names of people, theorems or formulas, so that a reader cannot tell which field it is from. Do not use any tool. Reply only with one line per number, in this form:\nNUMBER | description\n\n",
 'reworded':"Below are %d situations from different fields. They have nothing to do with each other. For a catalogue, write for each one how it works: what kinds of things there are, what acts on what, and how, as exactly as you can, in at most 30 words. Use the usual words of its own field. Do not use any tool. Reply only with one line per number, in this form:\nNUMBER | description\n\n"}
def js(path,name,P):
    open(path,'w').write("export const meta = {\n  name: '"+name+"',\n  description: 'A small model answers short lists from memory, without tools',\n  phases: [{ title: 'Ask' }],\n}\nconst P = "+json.dumps(P)+"\nconst out = []; let next = 0\nawait parallel(Array.from({ length: args.width }, () => async () => { while (next < P.length) { const p = P[next++]; let t = null; try { t = await agent(p.prompt, { label: p.id, phase: 'Ask', model: 'haiku' }) } catch (e) { t = null } out.push({ id: p.id, text: t }) } }))\nreturn out\n")
def split(Q,arm,r,n=16):
    """16 lists; the two sides of a link never stand in the same list"""
    while 1:
        L=Q[:]; r.shuffle(L); B=[L[i::n] for i in range(n)]
        if all(len({q['card'] for q in b})==len(b) for b in B): return [[q['q'] for q in b] for b in B]
def make():
    f,_,C=pool(); K=json.load(open(R+'cards2/key.json'))['cards']; M={m['id']:m for m in json.load(open(R+'merged.json'))}; r=random.Random(20261229); Q=[]
    for c in f:
        P=[p.split('=') for p in C[c]['pairs']]; m=M[K[c]['entry']]
        for s,o,i in(('a','b',0),('b','a',1)): Q.append(dict(q=len(Q),card=c,side=s,field=m['field_'+s],target=C[c]['side_'+o],shown=C[c]['side_'+s],text=f"[{m['field_'+s]}] {C[c]['side_'+s]}. Quantities: {'; '.join(p[i].strip() for p in P)}.",rule=f"[{m['field_'+s]}] {C[c]['rule'].rstrip('.')}."))
    L={a:split(Q,a,r) for a in ARMS}; json.dump(dict(Q=Q,lists=L),open(O+'questions.json','w'),indent=0,ensure_ascii=False); P=[]
    for a in ARMS:
        for i,b in enumerate(L[a]): t={'D1':'situation','D2':'situation','ourrule':'text'}.get(a,a); P.append(dict(id=f'{a}_{i+1}',prompt=ASK[t]%len(b)+'\n'.join(f"{j+1}. {Q[q]['rule' if a=='ourrule' else 'text']}" for j,q in enumerate(b))))
    r.shuffle(P); js(O+'ask1.js','short-lists-first-round',P); print('questions',len(Q),'calls',len(P)); print(next(p for p in P if p['id']=='build_1')['prompt'][:1000])
def second(p):
    d=json.load(open(O+'questions.json')); Q=d['Q']; T={}; P=[]; r=random.Random(20261230)
    for a in json.load(open(p)):
        arm,i=a['id'].rsplit('_',1)
        if arm in('build','reworded'):
            D=lines(a['text'],99)
            for j,q in enumerate(d['lists'][arm][int(i)-1]): T[arm,q]=' '.join(D.get(j+1,['']))
    for arm in('build','reworded'):
        L=split(Q,arm,r); d['lists'][arm+'2']=L
        for i,b in enumerate(L): P.append(dict(id=f'{arm}2_{i+1}',prompt=ASK['text']%len(b)+'\n'.join(f"{j+1}. [{Q[q]['field']}] {T[arm,q]}" for j,q in enumerate(b))))
        w=[len(T[arm,q['q']].split()) for q in Q]; print(arm,'texts',sum(bool(T[arm,q['q']]) for q in Q),'of',len(Q),'words',min(w),sorted(w)[len(w)//2],max(w))
    json.dump(d,open(O+'questions2.json','w'),indent=0,ensure_ascii=False); json.dump([dict(n=q['q'],text=T['build',q['q']]) for q in Q],open(O+'build_texts.json','w'),indent=0,ensure_ascii=False); r.shuffle(P); js(O+'ask2.js','short-lists-second-round',P); print('calls',len(P)); [print(Q[i]['shown'],'=>',T['build',i],'||',T['reworded',i]) for i in(3,50,120)]
def grade(ps):
    d=json.load(open(O+'questions2.json')); Q=d['Q']; N=collections.defaultdict(list); r=random.Random(20261231)
    for p in ps:
        for a in json.load(open(p)):
            arm,i=a['id'].rsplit('_',1)
            if arm in('build','reworded'): continue
            D=lines(a['text'])
            for j,q in enumerate(d['lists'][arm][int(i)-1]): N[q]+=[(arm.rstrip('2') if arm in('build2','reworded2') else arm,x) for x in D.get(j+1,[]) if x and x.lower().strip('.')!='none']
    I=[dict(q=q['q'],kind='link',shown=q['shown'],target=q['target'],names=N[q['q']]) for q in Q]
    for x in r.sample(I,40): o=r.choice([y for y in Q if y['card']!=Q[x['q']]['card']]); I.append(dict(x,kind='swapped',target=o['target']))
    r.shuffle(I)
    for i,x in enumerate(I): x['item']=i; r.shuffle(x['names'])
    both=set(r.sample(range(len(I)),24)); json.dump(I,open(O+'items_key.json','w'),indent=0,ensure_ascii=False)
    for g in range(4): L=[x for i,x in enumerate(I) if i%4==g or i in both]; os.makedirs(f'{O}grader_{g+1}',exist_ok=True); json.dump([dict(item=x['item'],shown=x['shown'],target=x['target'],names={str(k+1):n[1] for k,n in enumerate(x['names'])}) for x in L],open(f'{O}grader_{g+1}/items.json','w'),indent=1,ensure_ascii=False); print('grader',g+1,'items',len(L),'names',sum(len(x['names']) for x in L))
    print('names per arm',collections.Counter(a for q in N for a,_ in N[q]))
def test(A,B,cards):
    d=[A[c]-B[c] for c in cards]; u,v=sum(x>0 for x in d),sum(x<0 for x in d); return u,v,tail(u+v,u)
def verdict(add):
    """add[arm][card] = number of its two sides where the arm names the partner and D1 does not"""
    c=sorted(add['D2']); s={a:sum(add[a].values()) for a in add}; x,y=test(add['build'],add['D2'],c),test(add['build'],add['reworded'],c); v='PASS' if x[2]<=.05 and y[2]<=.05 else 'STOP' if s['build']<=s['D2'] else 'UNDECIDED'; return v,s,x,y
def score(ps):
    I={x['item']:x for x in json.load(open(O+'items_key.json'))}; Q=json.load(open(O+'questions2.json'))['Q']; V=collections.defaultdict(list)
    for p in ps:
        for v in json.load(open(p)): V[v['item']].append(set(map(int,v['same'])))
    assert set(V)==set(I); S={i:set.intersection(*V[i]) for i in V}; two=[(i,V[i]) for i in V if len(V[i])>1]; nm=sum(len(I[i]['names']) for i,_ in two); agree=sum(bool(set.intersection(*v))==bool(set.union(*v)) for i,v in two)/len(two); print('items judged by all four',len(two),'same answer to "named at all?" %.2f'%agree,'| single names marked differently %d of %d'%(sum(len(set.union(*v)-set.intersection(*v)) for i,v in two),nm))
    sw=[i for i in I if I[i]['kind']=='swapped']; bad=sum(bool(S[i]) for i in sw); print('swapped targets called named',bad,'of',len(sw)); hit=collections.defaultdict(set)
    for i,x in I.items():
        if x['kind']=='link':
            for k in S[i]: hit[x['names'][k-1][0]].add(x['q'])
    json.dump({a:sorted(hit[a]) for a in ARMS},open(O+'hits.json','w')); card={q['q']:q['card'] for q in Q}
    for a in ARMS: print(f'{a:9s} names {len(hit[a])} of {len(Q)} ({len(hit[a])/len(Q):.2f}), beyond D1 {len(hit[a]-hit["D1"])}')
    add={a:collections.Counter({c:0 for c in card.values()}) for a in ARMS if a!='D1'}
    for a in add:
        for q in hit[a]-hit['D1']: add[a][card[q]]+=1
    v,s,x,y=verdict(add); u=test(add['ourrule'],add['D2'],sorted(add['D2'])); print('build against D2: more in %d links, less in %d, p %.4f | build against reworded: %d, %d, p %.4f'%(x+y)); print('our rule alone against D2: %d, %d, p %.4f'%u,'-> bare builds',"ARE an address for this solver" if u[2]<=.05 else 'are not shown to be an address for this solver'); print('controls','hold' if bad<=4 and agree>=.8 else 'FAIL: not read','| VERDICT',v)
def power():
    r=random.Random(1)
    for nm,pd,pw,pb in(('nothing',.15,.15,.15),('stripping is worse',.15,.15,.08),('small gain',.15,.15,.22),('gain',.15,.15,.30),('large gain',.15,.15,.38),('reworded helps as much',.12,.28,.28)):
        W=collections.Counter()
        for _ in range(2000):
            add={a:{} for a in('D2','reworded','build')}
            for c in range(103):
                e=r.gauss(0,1)
                for a,p in(('D2',pd),('reworded',pw),('build',pb)):
                    z=0
                    for s in range(2):
                        if r.random()<.6: t=math.log(p/(1-p))*1.15+e; z+=r.random()<1/(1+math.exp(-t))
                    add[a][c]=z
            W[verdict(add)[0]]+=1
        print(f'{nm:24s}',{k:round(v/2000,3) for k,v in W.items()})
if __name__=='__main__': {'make':make,'second':lambda:second(sys.argv[2]),'grade':lambda:grade(sys.argv[2:]),'score':lambda:score(sys.argv[2:]),'power':power}[sys.argv[1]]()
