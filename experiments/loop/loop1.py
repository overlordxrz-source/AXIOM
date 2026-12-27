"""LOOP1: find a far relative, throw out false ones, solve with it.  Rules: research/preregistrations/LOOP1.md
share O4 O5 OLD: how often is a true relative among the first five (only the total is printed)"""
import json,os,sys,random; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','inner'),os.path.join(H,'..','known'),os.path.join(H,'..','layer')]
import inner2 as I; R=I.R; F=R+'LOOP1/'; F4=R+'INNER4/'; F5=R+'INNER5/'; K=I.KEEP.index(29)
def table():
    """one row per situation of INNER4's merged laws"""
    M=json.load(open(F4+'merged.json'))['laws']; U=[x['id'] for x in json.load(open(F4+'union.json'))]; return M,[dict(law=k,field=s['field'],name=s['name'],id=s['id'],at=U.index(s['id'])) for k,l in enumerate(M) for s in l['situations']]
def orders(o4,o5,old):
    """for every situation as a problem: candidates (other fields) in the order of step 29, of shared words; true relatives. Same rules as INNER5"""
    import numpy as np; from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer
    M,X=table(); at=[x['at'] for x in X]; law=np.array([x['law'] for x in X]); fld=np.array([x['field'] for x in X]); N=[set(stems(x['name'])) for x in X]; T=[json.load(open(F4+'texts.json'))[i] for i in at]; Q=[json.load(open(F5+'questions.json'))[i] for i in at]
    sd=np.load(old+'/i2_plain.npy',mmap_mode='r')[I.material()[0]].astype(float).std(0)[K]+1e-6; L=np.load(o4+'/i3_plain.npy')[at,K].astype(float); A=np.load(o5+'/i5_questions.npy')[at,K].astype(float); z=lambda B:(lambda b:b/np.linalg.norm(b,axis=1,keepdims=True))((B-B.mean(0))/sd)
    V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit(T+Q); S={'step 29':z(A)@z(L).T,'words':(V.transform(Q)@V.transform(T).T).toarray()}
    other=fld[:,None]!=fld[None]; stem=np.array([[bool(a&b) for b in N] for a in N]); same=law[:,None]==law[None]; right=same&other&~stem; pool=other&(~same|right)
    return M,X,right,pool,{k:[[int(j) for j in np.argsort(-s[i],kind='stable') if pool[i,j]] for i in range(len(X))] for k,s in S.items()}
def share(*a):
    import numpy as np; M,X,right,pool,O=orders(*a); q=[i for i in range(len(X)) if right[i].any()]; laws=sorted({X[i]['law'] for i in q}); per=lambda h:np.mean([np.mean([h[i] for i in q if X[i]['law']==l]) for l in laws])
    print('questions',len(q),'laws',len(laws))
    for k,o in O.items():
        for n in(1,3,5,10): print(k,'true relative among the first',n,'%.2f'%per({i:float(right[i][o[i][:n]].any()) for i in q}))
    g=np.random.default_rng(0)
    for n in(1,3,5,10): print('blind, first',n,'%.2f'%per({i:np.mean([right[i][g.permutation(np.where(pool[i])[0])[:n]].any() for _ in range(300)]) for i in q}))
def draw():
    """one situation per law by lot, blind to its place in any order; not among INNER5's marked texts; needs a far relative"""
    from match1 import stems; M,X=table(); r=random.Random(20261227); bad=set(json.load(open(F5+'told.json'))); Q=json.load(open(F5+'questions.json')); N=[set(stems(x['name'])) for x in X]; W=[]
    for l in range(len(M)):
        c=[i for i,x in enumerate(X) if x['law']==l and x['at'] not in bad and any(y['law']==l and y['field']!=x['field'] and not N[i]&N[j] for j,y in enumerate(X))]
        if c: i=r.choice(c); W.append(dict(n=l+1,row=i,field=X[i]['field'],situation=X[i]['name'],description=Q[X[i]['at']],rule=M[l]['rule']))
    r.shuffle(W); json.dump(W,open(F+'drawn.json','w'),ensure_ascii=False,indent=1)
    for k in(0,1): json.dump([{a:w[a] for a in('n','field','situation','description','rule')} for w in W[k::2]],open(F+f'write_{k+1}.json','w'),ensure_ascii=False,indent=1)
    print(len(W),'situations')
HEAD="""Below are COUNT separate questions from different fields. They have nothing to do with each other. Answer every one with one number. Do not use any tool, program, file or adviser; work it out yourself. For each question write exactly one line in this form:
NUMBER OF THE QUESTION | your working, at most 40 words | the answer as one plain number in the unit asked, without the unit
Always give a number, even if you are not sure. Write nothing else.
"""
CARD=" [A result from another field, which may or may not carry over to this question: CARD]"
def keep():
    """questions both agents agree on, nothing missing, ambiguous or given away"""
    D={d['n']:d for d in json.load(open(F+'drawn.json'))}; Z=json.load(open(F+'questions_raw.json')); out=[]; why={}
    for z in Z:
        c={x['n']:x for x in z['checked']}
        for w in z['written']:
            if not w['keep']: why[w['n']]='dropped by the writer: '+w['why_dropped']; continue
            k=c.get(w['n']); f=[] if k else ['not checked']
            if k: f=[t for t,b in(('numbers differ (%g, %g)'%(w['answer'],k['answer']),abs(w['answer']-k['answer'])>.01*abs(w['answer'])),('data missing',not k['enough_data']),('ambiguous',k['ambiguous']),('gives the law away',k['gives_law_away'])) if b]
            if f: why[w['n']]='; '.join(f)+(' | '+k['remark'] if k else '')
            else: out.append(dict(D[w['n']],question=w['question'],unit=w['unit'],answer=w['answer']))
    json.dump(sorted(out,key=lambda x:x['n']),open(F+'questions.json','w'),ensure_ascii=False,indent=1); print(len(out),'kept'); [print(n,why[n][:260]) for n in sorted(why)]
def calls(arm,first,last,only=None):
    """prompts for draws first..last; arm alone or told (cards.json: n -> card). About 12 questions a call, order by lot, never two of one law"""
    Q=json.load(open(F+'questions.json')); C=json.load(open(F+'cards.json')) if arm!='alone' else {}; Q=[q for q in Q if arm=='alone' or str(q['n']) in C]; P=[]
    for d in range(int(first),int(last)+1):
        r=random.Random(1000*d+7); L=Q[:]; r.shuffle(L); m=max(1,round(len(L)/12))
        for j in range(m): g=L[j::m]; P.append(dict(id=f'{arm}_{d}_{j}',arm=arm,draw=d,ns=[q['n'] for q in g],prompt=HEAD.replace('COUNT',str(len(g)))+'\n'+'\n'.join(f"{i}. {q['question']} (Unit: {q['unit'] or 'none'})"+(CARD.replace('CARD',C[str(q['n'])]['card']) if C else '') for i,q in enumerate(g,1))))
    json.dump(P,open(F+f'calls_{arm}_{first}.json','w'),ensure_ascii=False,indent=1); print(len(P),'calls of',[len(p['ns']) for p in P])
    open(F+f'ask_{arm}_{first}.js','w').write("""export const meta = {
  name: 'loop1-ask',
  description: 'A small model answers short lists of questions without tools',
  phases: [{ title: 'Ask' }],
}
const P = """+json.dumps([dict(id=p['id'],prompt=p['prompt']) for p in P],ensure_ascii=False)+"""
const out = []; let next = 0
await parallel(Array.from({ length: 3 }, () => async () => { while (next < P.length) { const p = P[next++]; let t = null; try { t = await agent(p.prompt, { label: p.id, phase: 'Ask', model: 'haiku', effort: 'low' }) } catch (e) { t = null } out.push({ id: p.id, text: t }) } }))
return out
""")
def number(t):
    import re; t=re.sub(r'(?<=\d),(?=\d{3})','',t.replace('−','-').replace('×10^','e').replace('x10^','e')); m=re.findall(r'-?\d+(?:\.\d+)?(?:e[-+]?\d+)?|-?\.\d+',t); return float(m[-1]) if m else None
def answers(name):
    """tries as rows: n, draw, arm, value, right; lines that cannot be read count as no answer"""
    import re; P={p['id']:p for p in json.load(open(F+f'calls_{name}.json'))}; A={q['n']:q['answer'] for q in json.load(open(F+'questions.json'))}; T=[]
    for x in json.load(open(F+f'raw_{name}.json')):
        p=P[x['id']]; g={}
        for l in (x['text'] or '').split('\n'):
            m=re.match(r'^\W*(\d+)\W*\|(.*)\|(.*?)\|?\s*$',l)
            if m: g[int(m[1])]=(m[2].strip(),number(m[3]))
        for i,n in enumerate(p['ns'],1): w,v=g.get(i,('',None)); T.append(dict(n=n,arm=p['arm'],draw=p['draw'],value=v,right=v is not None and abs(v-A[n])<=.02*abs(A[n]),working=w))
    return T
def read(name):
    import collections; T=answers(name); D=json.load(open(F+'questions.json')); r=collections.defaultdict(list); [r[t['n']].append(t) for t in T]; c=collections.Counter(sum(t['right'] for t in v) for v in r.values()); w=[len(t['working'].split()) for t in T]
    print(name,'| tries',len(T),'without a number',sum(t['value'] is None for t in T),'| right %.2f'%(sum(t['right'] for t in T)/len(T)),'| questions by number right',dict(sorted(c.items())),'| words of working, mean %.0f, largest %d'%(sum(w)/len(w),max(w))); return {n:sum(t['right'] for t in v) for n,v in r.items()}
if __name__=='__main__': globals()[sys.argv[1]](*sys.argv[2:])
