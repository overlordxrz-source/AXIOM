"""RECALL1: how many of the sourced links does the solver name by itself?   Rule: research/preregistrations/RECALL1.md
python3 -B recall1.py make | grade ANSWERS.json | score GRADES.json"""
import json,random,sys,os,collections,math
H=os.path.dirname(os.path.abspath(__file__)); R=H+'/../../results/KNOWN1/'; O=H+'/../../results/RECALL1/'
def pool():
    k=json.load(open(R+'cards2/key.json')); K=k['cards']; A={x['card']:x for b in range(1,12) for x in json.load(open(f'{R}answers/batch_{b}.json'))}; C={x['card']:x for b in range(1,12) for x in json.load(open(f'{R}cards2/batch_{b}.json'))}
    skip=set(k['out'])|set(k['arguable']); f=[c for c,v in K.items() if v['label'] not in('true','false') and c not in skip and A[c]['stated']==A[c]['same']==A[c]['answers']==1]
    seen=set(); T=[]
    for c,v in sorted(K.items()):
        if v['label']=='true' and v['entry'] not in seen: seen.add(v['entry']); T.append(c)
    return f,T,C
HEAD="Below are %d situations from different fields. They have nothing to do with each other. For each one name up to three situations from OTHER fields that have exactly the same mathematical form, the closest first. Name the field and the kind of thing meant, in at most fifteen words each. Do not solve anything, do not use any tool, answer from memory. If you know none, write \"none\". Reply only with one line per situation, in this form:\nNUMBER | first | second | third\n\n"
def make():
    f,T,C=pool(); r=random.Random(20261227); Q=[]
    for c in f+T:
        side=r.choice('ab'); P=[p.split('=') for p in C[c]['pairs']]; assert all(len(p)==2 for p in P),(c,C[c]['pairs']); own=[p[0 if side=='a' else 1].strip() for p in P]
        for arm in('situation','rule'): Q.append(dict(card=c,arm=arm,kind='famous' if c in T else 'link',shown=C[c]['side_'+side],target=C[c]['side_b' if side=='a' else 'side_a'],text=f"{C[c]['side_'+side]}. Quantities: {'; '.join(own)}."+(f" Rule: {C[c]['rule'].rstrip('.')}." if arm=='rule' else '')))
    B=[]
    for arm in('situation','rule'):
        L=[q for q in Q if q['arm']==arm]; r.shuffle(L); n=8; B+=[L[i::n] for i in range(n)]
    for i,b in enumerate(B):
        for j,q in enumerate(b): q.update(batch=i+1,no=j+1)
    json.dump(Q,open(O+'questions.json','w'),indent=1,ensure_ascii=False)
    P=[HEAD%len(b)+'\n'.join(f"{q['no']}. {q['text']}" for q in b) for b in B]
    open(O+'ask.js','w').write("export const meta = {\n  name: 'name-matching-situations',\n  description: 'A small model names situations of the same mathematical form, from memory',\n  phases: [{ title: 'Ask' }],\n}\nconst P = "+json.dumps(P)+"\nconst out = []; let next = 0\nawait parallel(Array.from({ length: args.width }, () => async () => { while (next < P.length) { const i = next++; const t = await agent(P[i], { label: 'batch ' + (i + 1), phase: 'Ask', model: 'haiku' }); out.push({ batch: i + 1, text: t }) } }))\nreturn out\n")
    print('links',len(f),'famous',len(T),'questions',len(Q),'batches',[len(b) for b in B]); print(P[0][:900]); print(P[8][600:1100])
def answers(p):
    Q=json.load(open(O+'questions.json')); at={(q['batch'],q['no']):q for q in Q}
    for a in json.load(open(p)):
        for l in str(a['text']).splitlines():
            x=[y.strip() for y in l.strip().strip('|').split('|')]
            if x[0].rstrip('.').isdigit() and (a['batch'],int(x[0].rstrip('.'))) in at: at[a['batch'],int(x[0].rstrip('.'))]['said']=x[1:4]
    return Q
def grade(p):
    Q=answers(p); print('without an answer line',sum('said' not in q for q in Q),'of',len(Q)); r=random.Random(20261228); I=[dict(card=q['card'],arm=q['arm'],kind=q['kind'],shown=q['shown'],target=q['target'],said=q.get('said',[])) for q in Q]
    S=[]
    for q in r.sample([i for i in I if i['kind']=='link'],40): o=r.choice([i for i in I if i['card']!=q['card'] and i['kind']=='link']); S.append(dict(q,target=o['target'],kind='swapped'))
    I+=S; r.shuffle(I); h=len(I)//2; both=r.sample(range(len(I)),40); G=[sorted(set(range(h))|set(both)),sorted(set(range(h,len(I)))|set(both))]
    for i,x in enumerate(I): x['item']=i
    json.dump(I,open(O+'items_key.json','w'),indent=1,ensure_ascii=False)
    for g,L in enumerate(G): os.makedirs(f'{O}grader_{g+1}',exist_ok=True); json.dump([{k:I[i][k] for k in('item','shown','target','said')} for i in L],open(f'{O}grader_{g+1}/items.json','w'),indent=1,ensure_ascii=False); print('grader',g+1,len(L))
def score(ps):
    I={i['item']:i for i in json.load(open(O+'items_key.json'))}; V=collections.defaultdict(list)
    for g,p in enumerate(ps):
        for v in json.load(open(p)): V[v['item']].append((g,v['first'],v['any']))
    assert set(V)==set(I); two=[v for v in V.values() if len(v)==2]; print('judged by both',len(two),'same mark for any:',sum(a[2]==b[2] for a,b in two)/len(two))
    m=lambda i,k:min(v[k] for v in V[i])      # strict: both graders must say yes where both looked
    sw=[m(i,2)==2 for i in I if I[i]['kind']=='swapped']; print('swapped targets called named',sum(sw),'of',len(sw)); res={}
    for arm in('situation','rule'):
        for kind in('link','famous'):
            L=[i for i in I if I[i]['kind']==kind and I[i]['arm']==arm]; a=sum(m(i,2)==2 for i in L); print(f'{arm:9s} {kind:6s} named {a} of {len(L)} ({a/len(L):.2f}), first place {sum(m(i,1)==2 for i in L)}, field only {sum(m(i,2)==1 for i in L)}'); res[arm,kind]=(a,len(L))
    ok=sum(sw)<=4 and res['situation','famous'][0]>=3 and sum(a[2]==b[2] for a,b in two)/len(two)>=.8; a,n=res['situation','link']; s=a/n; w=1.96*math.sqrt(s*(1-s)/n)
    print('controls','hold' if ok else 'FAIL: not read','| share %.2f, 95%% %.2f to %.2f'%(s,s-w,s+w),'| not named',n-a,'->','MOSTLY KNOWN' if s>=.5 else 'ENOUGH UNNAMED' if (n-a)*22/24>=75 else 'TOO FEW UNNAMED')
    both=[c for c in {I[i]['card'] for i in I if I[i]['kind']=='link'} if all(m(i,2)<2 for i in I if I[i]['card']==c and I[i]['kind']=='link')]; print('named in neither arm',len(both)); json.dump(sorted(both),open(O+'unnamed.json','w'))
if __name__=='__main__': {'make':lambda:make(),'grade':lambda:grade(sys.argv[2]),'score':lambda:score(sys.argv[2:])}[sys.argv[1]]()
