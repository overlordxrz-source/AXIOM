"""MATCH1: do two descriptions of linked situations, each written alone, find each other in a pool?   research/preregistrations/MATCH1.md
make | power | pool WRITTEN.json | score GROUPS.json WRITTEN.json PICKS.json"""
import json,random,sys,os,collections,math,re
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'..','..','results'); O=os.path.join(R,'MATCH1',''); S=os.path.join(R,'STRIP1','')
Q=json.load(open(S+'questions2.json'))['Q']; ARMS=('bare','plain'); TOP=5
HEAD="Below are %d situations, given by name only. They have nothing to do with each other. Describe each one in one or two sentences, at most 40 words: what things there are and what acts on what, and then the law: how the quantities depend on each other, what stays the same, what is largest or smallest. %s No names of laws or persons, no formulas, no symbols. Do not use any tool. Reply only with one line per number, in this form:\nNUMBER | description\n\n"
STYLE={'bare':'Use NO word that belongs to a field and no name of a real thing, only general words, so that a reader cannot tell which field it is from.','plain':'Use the ordinary words of its field.'}
FIND="Part A holds %d short descriptions of situations. Part B holds %d more, all from other fields than those in part A. For each one in part A choose the five in part B whose mathematical form is most nearly the same, the closest first. Always give five. Do not solve anything, do not use any tool. Reply only with one line per description of part A, in this form (numbers of part B after the first bar):\nA-NUMBER | B-NUMBER | B-NUMBER | B-NUMBER | B-NUMBER | B-NUMBER\n\n"
def js(path,name,P):
    open(path,'w').write('''export const meta = {
  name: '%s',
  description: 'A small model answers short lists from memory, without tools',
  phases: [{ title: 'Ask' }],
}
const P = %s
const out = []; let next = 0
await parallel(Array.from({ length: args.width }, () => async () => { while (next < P.length) { const p = P[next++]; let t = null; try { t = await agent(p.prompt, { label: p.id, phase: 'Ask', model: 'haiku' }) } catch (e) { t = null } out.push({ id: p.id, text: t }) } }))
return out
'''%(name,json.dumps(P,ensure_ascii=False)))
def rows(t):
    t=re.sub(r'^\s*SubagentHandback\(\{\s*message:\s*["`\']','',str(t)); t=re.sub(r'["`\']\s*\}\)\s*$','',t).replace('\\n','\n'); D={}
    for l in t.splitlines():
        m=re.match(r'\s*\|?\s*(?:A-?\s*)?(\d+)\s*(?:\.?\s*\||[.:)])\s*(.*)$',l)
        if m and m[2].strip(): k=int(m[1]); y=m[2].strip().strip('|').strip(); D[k]=D[k]+' | '+y if k in D else y      # several lines for one number are joined, none replaces another
    return D
def make():
    r=random.Random(20270103); lists={}
    for a in ARMS:
        while 1:
            q=list(range(206)); r.shuffle(q); L=[q[i::16] for i in range(16)]
            if all(len({Q[x]['card'] for x in l})==len(l) for l in L): break
        lists[a]=L
    P=[dict(id=f'{a}_{i+1}',prompt=HEAD%(len(l),STYLE[a])+'\n'.join(f"{j+1}. [{Q[x]['field']}] {Q[x]['shown']}" for j,x in enumerate(l))) for a in ARMS for i,l in enumerate(lists[a])]     # the name only: the lists of quantities were written by an author who knew both sides and give the partner away
    # same question groups and same pool order in both arms; the pool leaves out the field of the questions
    F=collections.defaultdict(list)
    for q in Q: F[q['field']].append(q['q'])
    G=[]
    for f in sorted(F):
        x=F[f][:]; r.shuffle(x); n=math.ceil(len(x)/20)
        for i in range(n): b=[q['q'] for q in Q if q['field']!=f]; r.shuffle(b); G.append(dict(field=f,A=x[i::n],B=b))
    c=r.sample(range(206),20); b=[x for x in r.sample(range(206),206)]
    json.dump(dict(lists=lists,groups=G,control=dict(A=c,B=b)),open(O+'plan.json','w')); r.shuffle(P); js(O+'write.js','short-descriptions',P); print('writing calls',len(P),'| groups',len(G),[(g['field'],len(g['A']),len(g['B'])) for g in G]); print(P[0]['prompt'][:1200])
def texts(f):
    d=json.load(open(O+'plan.json'))['lists']; T={a:{} for a in ARMS}
    for x in json.load(open(f)):
        a,i=x['id'].rsplit('_',1); D=rows(x['text'])
        for j,q in enumerate(d[a][int(i)-1]):
            if D.get(j+1): T[a][q]=D[j+1]
    return T
def pool(f):
    T=texts(f); d=json.load(open(O+'plan.json')); P=[]
    for a in ARMS: w=sorted(len(t.split()) for t in T[a].values()); print(a,'texts',len(T[a]),'of 206, words',w[len(w)//10],w[len(w)//2],w[-len(w)//10])
    assert all(len(T[a])==206 for a in ARMS),'missing texts: repeat those calls once'
    def ask(id,A,B,TA,TB): return dict(id=id,prompt=FIND%(len(A),len(B))+'PART A\n'+'\n'.join(f'A{j+1}. {TA[x]}' for j,x in enumerate(A))+'\n\nPART B\n'+'\n'.join(f'B{j+1}. {TB[x]}' for j,x in enumerate(B)))
    for i,g in enumerate(d['groups']):
        for a in ARMS: P.append(ask(f'{a}_{i+1}',g['A'],g['B'],T[a],T[a]))
    c=d['control']; p=ask('control_1',c['A'],c['B'],T['bare'],T['plain']); p['prompt']=p['prompt'].replace(', all from other fields than those in part A',''); P.append(p)
    random.Random(20270104).shuffle(P); json.dump({a:[T[a][q] for q in range(206)] for a in ARMS},open(O+'texts.json','w'),indent=0,ensure_ascii=False); js(O+'find.js','matching-short-descriptions',P); print('finding calls',len(P))
def tail(n,k): return sum(math.comb(n,i) for i in range(k,n+1))/2**n if n else 1.
def test(A,B):
    """per link: number of its two sides found; one-sided sign test that A finds more than B"""
    c=collections.Counter()
    for q in Q: c[q['card']]+=(q['q'] in A)-(q['q'] in B)
    u,v=sum(x>0 for x in c.values()),sum(x<0 for x in c.values()); return u,v,tail(u+v,u)
def verdict(u,w): return 'BARE BETTER' if u[2]<=.05 else 'PLAIN BETTER' if w[2]<=.05 else 'NO DIFFERENCE SHOWN'
def stems(t):
    from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS as W
    st=lambda w:re.sub(r'(ations?|ings?|ed|es|s|ly|al|ity)$','',w) if len(w)>5 else re.sub(r's$','',w); return [st(w) for w in re.findall(r'[a-z]{3,}',t.lower()) if w not in W]
def clean():
    """the links whose two names share no word stem: only these decide"""
    N=collections.defaultdict(list)
    for q in Q: N[q['card']].append(set(stems(q['shown'])))
    return {c for c,(a,b) in N.items() if not a&b}
def near(TA,TB):
    """word overlap: stems without common words, weighted by rarity in the pool; the pool leaves out the field of the question"""
    from sklearn.feature_extraction.text import TfidfVectorizer
    v=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit(TB); M=(v.transform(TA)@v.transform(TB).T).toarray(); r=random.Random(5); noise=[r.random()*1e-9 for _ in range(206)]
    return M,{q['q']:sorted((x['q'] for x in Q if x['field']!=q['field']),key=lambda x:-(M[q['q'],x]+noise[x]))[:TOP] for q in Q}
def score(gf,wf,pf):
    T=texts(wf); L={a:[T[a][q] for q in range(206)] for a in ARMS}; d=json.load(open(O+'plan.json')); fam={}
    for i,g in enumerate(json.load(open(gf))):
        for c in g: assert c not in fam; fam[c]=i
    assert len(fam)==103; right={q['q']:{x['q'] for x in Q if fam[x['card']]==fam[q['card']] and x['q']!=q['q'] and x['field']!=q['field']} for q in Q}; own={q['q']:{x['q'] for x in Q if x['card']==q['card'] and x['q']!=q['q']} for q in Q}
    r=random.Random(7); wrong={}
    for q in Q: wrong[q['q']]={r.choice([x['q'] for x in Q if x['field']!=q['field'] and x['q'] not in right[q['q']]])}
    n={q['q']:sum(x['field']!=q['field'] for x in Q) for q in Q}; ch=lambda K:sum(1-math.comb(n[q]-len(K[q]),TOP)/math.comb(n[q],TOP) for q in n)/206
    hit=lambda P,K,k=TOP:{q for q in P if K[q]&set(P[q][:k])}
    pick={a:{} for a in ARMS}; con={}; odd=0
    for x in json.load(open(pf)):
        a,i=x['id'].rsplit('_',1); g=d['control'] if a=='control' else d['groups'][int(i)-1]; D=rows(x['text'])
        for j,q in enumerate(g['A']):
            z=[int(y) for y in re.findall(r'\d+',D.get(j+1,''))]; ok=[y for y in dict.fromkeys(z) if 1<=y<=len(g['B'])][:TOP]; odd+=len(ok)<TOP; (con if a=='control' else pick[a])[q]=[g['B'][y-1] for y in ok]
    old={'bare':[x['text'] for x in sorted(json.load(open(S+'build_texts.json')),key=lambda x:x['n'])]}; raw=[q['shown'] for q in Q]
    way={'words '+a:near(L[a],L[a])[1] for a in ARMS}; way['words name']=near(raw,raw)[1]; way['words old bare']=near(old['bare'],old['bare'])[1]
    for a in ARMS: way['reader '+a]=pick[a]
    print('chance, partner or one of the same law: %.3f, partner only %.3f'%(ch(right),ch(own)),'| lines with fewer than five numbers',odd)
    for w,P in way.items(): print(f'{w:15s} right in the first five {len(hit(P,right)):3d} of 206 | the partner itself {len(hit(P,own)):3d} | right in first place {len(hit(P,right,1)):3d} | a wrong one drawn by lot {len(hit(P,wrong)):3d}')
    M,_=near(L['bare'],L['plain']); print('same situation, bare text to plain text: words',sum(q in sorted(range(206),key=lambda x:-M[q,x])[:TOP] for q in range(206)),'of 206 | reader',sum(q in con[q] for q in con),'of',len(con))
    def two(n,a,b,keep=None):
        A,B=(hit(way[x],right) for x in(a,b))
        if keep is not None: A,B=A&keep,B&keep
        u,w=test(A,B),test(B,A); print(f'{n:44s} {len(A)} to {len(B)} | links {u[0]} to {u[1]} | p {u[2]:.4f}, other way {w[2]:.4f} | {verdict(u,w)}'); return verdict(u,w)
    C=clean(); K={q['q'] for q in Q if q['card'] in C}; print('links whose names share no word stem',len(C),'| found among their 2 x that many sides:',{w:len(hit(P,right)&K) for w,P in way.items()})
    two('READER, DECIDES: bare against plain','reader bare','reader plain',K); two('WORDS, DECIDES (1): bare against plain','words bare','words plain',K); two('WORDS, DECIDES (2): bare against name','words bare','words name',K); print('all 103 links, beside:')
    two('  reader: bare against plain','reader bare','reader plain'); two('  words (1): bare against plain','words bare','words plain'); two('  words (2): bare against name','words bare','words name')
    two('beside: reader against words, bare','reader bare','words bare'); two('beside: reader against words, plain','reader plain','words plain')
    p=os.path.join(O,'flags.json')
    if os.path.exists(p): F={x['n'] for x in json.load(open(p)) if x['flag']}; bad={q['card'] for q in Q if q['q'] in F}; keep={q for q in K if Q[q]['card'] not in bad}; print('links whose two bare texts hold no field word',len(keep)//2); two('  reader','reader bare','reader plain',keep); two('  words','words bare','words plain',keep)
    json.dump({w:sorted(hit(P,right)) for w,P in way.items()},open(O+'found.json','w'))
def power(n=103):
    r=random.Random(1); n=len(clean()); print('links that decide',n)
    for a,b in((.5,.5),(.5,.58),(.5,.65),(.5,.72),(.15,.15),(.15,.22),(.15,.3)):
        W=0
        for _ in range(3000):
            u=v=0
            for c in range(n):
                e=r.gauss(0,1); z=[sum(r.random()<1/(1+math.exp(-(math.log(p/(1-p))*1.15+e))) for s in range(2)) for p in(a,b)]; u+=z[1]>z[0]; v+=z[1]<z[0]
            W+=tail(u+v,u)<=.05
        print(f'plain {a:.2f} bare {b:.2f}: "bare better" in {W/3000:.2f}')
if __name__=='__main__': {'make':make,'power':power,'pool':lambda:pool(sys.argv[2]),'score':lambda:score(*sys.argv[2:5])}[sys.argv[1]]()
