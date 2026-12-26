"""INNER5: INNER4 with a problem side that does not state its law.  Rules: research/preregistrations/INNER5.md
calls OUT (question calls) | sheet (checker's sheet, law-telling texts planted) | states OUT (/usr/bin/python3) | score OUT4 OUT5 OLD | fake SEED LEAD"""
import json,os,random,sys,re; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'..','known'),os.path.join(H,'..','layer')]
import inner2 as I; KEEP=I.KEEP; STEP=29; R=I.R; F=R+'INNER5/'; F4=R+'INNER4/'
ASK='''Below are COUNT situations, given by name only. They have nothing to do with each other. Describe each one as somebody would who has met it but has not yet worked out how it behaves, in one or two sentences, at most 40 words: what things there are, what acts on what, what can be measured or chosen, and at the end the question one would like to have answered. Do not say how the quantities depend on each other, what stays the same, or what is largest or smallest, and do not hint at the answer. Use the ordinary words of its field. No names of laws or persons, no formulas, no symbols. Do not use any tool. Reply only with one line per number, in this form:
NUMBER | description
'''
def calls(out):
    """the same 13 names to a call as in INNER4: never two of one law"""
    C=json.load(open(F4+'calls.json')); U=json.load(open(F4+'union.json')); json.dump([dict(id='q'+c['id'][1:],ids=c['ids'],prompt=ASK.replace('COUNT',str(len(c['ids'])))+'\n'+'\n'.join(f"{k}. [{U[i]['field']}] {U[i]['name']}" for k,i in enumerate(c['ids'],1))) for c in C],open(out,'w'),ensure_ascii=False,indent=1); print(len(C),'calls')
def sheet():
    """all question texts, and 12 law-telling texts of INNER4 as planted ones, order by lot"""
    Q=json.load(open(F+'questions.json')); T=json.load(open(F4+'texts.json')); r=random.Random(5); L=[('q',i,t) for i,t in enumerate(Q)]+[('law',i,T[i]) for i in r.sample(range(len(T)),12)]; r.shuffle(L); json.dump({str(k):[a,i] for k,(a,i,_) in enumerate(L,1)},open(F+'sheet_key.json','w')); open(F+'sheet.txt','w').write('\n'.join(f'{k} | {t}' for k,(_,_,t) in enumerate(L,1))+'\n'); print(len(L),'lines')
def states(out):
    import numpy as np; from nb import load
    m,t,c=load()
    for k,T in (('questions',json.load(open(F+'questions.json'))),('names',[x['name'] for x in json.load(open(F4+'union.json'))])):
        ids=[[c['bos_token_id']]+t.encode(s,add_special_tokens=False).ids for s in T]; A=np.zeros((len(T),len(KEEP),c['hidden_size']),np.float32); o=sorted(range(len(T)),key=lambda i:len(ids[i]))
        for i in range(0,len(o),8): g=o[i:i+8]; A[g]=I.batch(m,[ids[j] for j in g],KEEP)
        assert np.isfinite(A).all(); np.save(f'{out}/i5_{k}.npy',A); print(k,A.shape,flush=True)
def score(o4,o5,old,fake=None):
    import numpy as np; from match1 import stems; from layer1 import flip; from sklearn.feature_extraction.text import TfidfVectorizer; g=np.random.default_rng(1)
    M=json.load(open(F4+os.environ.get('MERGED','merged.json')))['laws']; U=[x['id'] for x in json.load(open(F4+'union.json'))]; X=[dict(law=k,field=s['field'],name=s['name'],at=U.index(s['id'])) for k,l in enumerate(M) for s in l['situations']]; at=[x['at'] for x in X]; n=len(X)
    law=np.array([x['law'] for x in X]); fld=np.array([x['field'] for x in X]); N=[set(stems(x['name'])) for x in X]; T=[json.load(open(F4+'texts.json'))[i] for i in at]; sd=np.load(old+'/i2_plain.npy',mmap_mode='r')[I.material()[0]].astype(float).std(0)+1e-6; L=np.load(o4+'/i3_plain.npy').astype(float)[at]
    if fake is None: Q=[json.load(open(F+'questions.json'))[i] for i in at]; QS=np.load(o5+'/i5_questions.npy').astype(float)[at]; NS=np.load(o5+'/i5_names.npy').astype(float)[at]; bad=set(json.load(open(F+'told.json'))); ok=np.array([a not in bad for a in at])
    else:        # made-up question sides: noise of the size of the real spread, plus LEAD times the real law text at step 29, plus a mark common to all
        r=np.random.default_rng(int(fake[0])); Q=[' '.join(r.permutation(' '.join(T).split())[:35]) for _ in T]; QS=L.mean(0)+r.normal(size=L.shape)*sd+r.normal(size=L.shape[1:])*sd; QS[:,KEEP.index(STEP)]+=float(fake[1])*(L-L.mean(0))[:,KEEP.index(STEP)]; NS=QS; ok=np.ones(n,bool)
    other=fld[:,None]!=fld[None]; stem=np.array([[bool(a&b) for b in N] for a in N]); same=law[:,None]==law[None]; right=same&other&~stem; pool=other&(~same|right); q=np.where(right.any(1)&ok)[0]; laws=np.unique(law[q]); per=lambda x,l=None:np.array([x[law[q]==v].mean() for v in(laws if l is None else l)])
    def sim(A,k): a=(A[:,k]-A[:,k].mean(0))/sd[k]; b=(L[:,k]-L[:,k].mean(0))/sd[k]; a/=np.linalg.norm(a,axis=1,keepdims=True); b/=np.linalg.norm(b,axis=1,keepdims=True); return a@b.T      # each side centred on itself
    def place(A,right=right,pool=pool,q=q): A=A+g.random(A.shape)*1e-9; return np.array([1+int((A[i][pool[i]]>A[i][right[i]].max()).sum()) for i in q],float)
    def words(A): V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit(T+A); return (V.transform(A)@V.transform(T).T).toarray()
    blind=np.array([(pool[i].sum()+1)/(right[i].sum()+1) for i in q]); O={'shared words':place(words(Q)),**{f'step {k}':place(sim(QS,i)) for i,k in enumerate(KEEP)},'name alone, shared words':place(words([x['name'] for x in X])),'name alone, step 29':place(sim(NS,KEEP.index(STEP))),'INNER4: law text on both sides, step 29':place(sim(L,KEEP.index(STEP)))}
    d=[]
    for _ in range(200):
        l=law.copy()
        for w in np.unique(fld): k=np.where(fld==w)[0]; l[k]=l[g.permutation(k)]
        s=l[:,None]==l[None]; rr=s&other; qq=np.where(rr.any(1)&ok)[0]; d.append((place(sim(QS,KEEP.index(STEP)),rr,other,qq)/np.array([(other[i].sum()+1)/(rr[i].sum()+1) for i in qq])).mean())
    print(f'situations {n} | questions asked {len(q)} | laws {len(laws)} | candidates {pool[q].sum(1).min()} to {pool[q].sum(1).max()} | control: laws dealt anew need {np.mean(d):.2f} of the blind tries (limit .80)'); print(f"{'blind order (exact)':42s} mean tries {per(blind).mean():6.1f}")
    for k,x in O.items(): print(f'{k:42s} mean tries {per(x).mean():6.1f}  geometric {np.exp(per(np.log(x)).mean()):5.1f}  half of the questions within {np.median(x):4.0f}')
    a=per(np.log(O['step 29']))
    for t,k in(('(1) DECIDES: step 29 against shared words','shared words'),('(2) step 29 against word vectors','step 0')): z=per(np.log(O[k]))-a; se=z.std(ddof=1)/len(z)**.5; p=flip(z); print(f"{t:44s} tries divided by {np.exp(z.mean()):.2f} (95% {np.exp(z.mean()-1.96*se):.2f} to {np.exp(z.mean()+1.96*se):.2f}), laws {(z>0).sum()} to {(z<0).sum()}, p {p:.5f} -> {'YES' if p<=.05 else 'not shown'}")
    s=per(O['step 29']).mean()/per(blind).mean(); print(f"(3) step 29 needs {s:.2f} of the blind tries -> {'YES' if s<=1/3 else 'no'}"); print('VOID' if len(laws)<20 or len(q)<100 or np.mean(d)<.8 else 'not void')
    for t,l in(('widely stated',[v for v in laws if M[v]['stated']]),('not',[v for v in laws if not M[v]['stated']])): print(f"beside, link {t}: {len(l)} laws, blind {per(blind,l).mean():.0f}, words {per(O['shared words'],l).mean():.0f}, step 29 {per(O['step 29'],l).mean():.0f}")
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='score': score(*a[1:])
    elif a[0]=='fake': S='/private/tmp/claude-501/s/723110316957/scratchpad'; score(S+'/inner4',None,S+'/inner',a[1:3])
    else: dict(calls=calls,sheet=sheet,states=states)[a[0]](*a[1:])
