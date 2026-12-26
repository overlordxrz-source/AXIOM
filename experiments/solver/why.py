"""WHY1: did a wrong try fail in the method or only in the calculation?   Rules: research/preregistrations/WHY1.md
python3 -B why.py pack TRIES FOLDER [spare]   makes the sheets for two sorters (no arm, no mark, no true answer) with planted tries mixed in
python3 -B why.py score TRIES FOLDER          reads FOLDER/sorted_1.json, sorted_2.json     |  python3 -B why.py test"""
import sys,os,json,random,ast,math; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import room as R
PER=3      # wrong tries looked at per problem and arm
PLANT=[    # (problem, what it is, text): written by me from the solutions; E1 only a number wrong, E2 unit or algebra slip, M wrong method
(26,'E1',"The road price times the sine on land must equal the sea price times the sine at sea, both sines measured from the perpendicular to the coast.\nLand leg: sqrt(80^2 + 35^2) = 87.32 km, sine = 35/87.32 = 0.4008.\nThe ship covers 145 - 35 = 110 km along the coast. Sea leg: sqrt(60^2 + 110^2) = 115.3 km, sine = 110/115.3 = 0.9540.\nSea price = 0.15 * 0.4008 / 0.9540 = 0.0630.\n\nANSWER: 0.0630"),
(27,'E1',"The deviation is twice the glancing angle, so in first order the angle is 16.0 degrees.\n$2d \\sin\\theta = n\\lambda$ gives $\\sin\\theta_3 = 3 \\sin 16.0^\\circ = 3 \\times 0.2756 = 0.8269$.\n$\\theta_3 = \\arcsin(0.8269) = 52.1^\\circ$. The beam is turned by $2 \\times 52.1 = 104.2$ degrees.\n\nANSWER: 104.2"),
(29,'E1',"After the merger the sales are 318, 96, 168 and 18. Total = 318 + 96 + 168 + 18 = 590.\nHHI = sum of squared shares = (318^2 + 96^2 + 168^2 + 18^2)/590^2 = 138888/348100 = 0.3990.\nEquivalent number of equal firms = 1/0.3990 = 2.506.\n\nANSWER: 2.506"),
(28,'E2',"The mean free gap is 12 - 8 = 4 nm and the gaps are exponential.\nFirst rod: (1/4) e^(-11/4) = 0.01598 per nm. Second rod: it starts at least 8 nm further out, (1/4)(3/4) e^(-3/4) = 0.08857 per nm. A third one is impossible before 16 nm.\nSum = 0.10455 per nm. One micrometre is 100 nm, so the density is 10.46 per micrometre.\n\nANSWER: 10.46"),
(26,'E2',"At the best port the costs balance: 0.15 * sin(a) = c * sin(b), a and b measured from the perpendicular to the coast.\nsin(a) = 35/sqrt(80^2+35^2) = 0.4008, sin(b) = 110/sqrt(60^2+110^2) = 0.8779.\nSolving for c: c = 0.15 * 0.8779/0.4008 = 0.3286.\n\nANSWER: 0.3286"),
(27,'M',"The order of the reflection multiplies the angle. In first order the beam leaves at 32.0 degrees, so in third order it leaves at 3 * 32.0 = 96.0 degrees.\n\nANSWER: 96.0"),
(25,'M',"The old paint absorbs 100% - 84% = 16% of the light. With three times the absorption the new one absorbs 3 * 16% = 48%. So it reflects 100% - 48% = 52%.\n\nANSWER: 52"),
(28,'M',"Far from the wall the rods are 12 nm apart on average, and the wall does not change the mean number per length. Density = 1/(12 nm) = 0.08333 per nm = 83.33 per micrometre.\n\nANSWER: 83.33")]
F={k:getattr(math,k) for k in 'sqrt sin cos tan asin acos atan sinh cosh tanh atanh asinh exp log log2 log10 pi e radians degrees floor ceil factorial comb'.split()}; F.update(abs=abs,min=min,max=max,sum=sum,round=round,range=range,len=len)
OK=(ast.Expression,ast.BinOp,ast.UnaryOp,ast.Call,ast.Name,ast.Load,ast.Store,ast.Constant,ast.operator,ast.unaryop,ast.GeneratorExp,ast.ListComp,ast.comprehension,ast.Tuple,ast.List,ast.IfExp,ast.Compare,ast.cmpop,ast.Subscript,ast.BoolOp,ast.boolop)
def value(e):
    """a sorter's one-line expression, computed exactly by the program; None if there is none or it is not plain arithmetic"""
    if not e: return None
    try:
        t=ast.parse(e.strip(),mode='eval'); assert all(isinstance(n,OK) for n in ast.walk(t)) and len(e)<2000; own={n.id for n in ast.walk(t) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store)}
        assert all(n.id in F or n.id in own for n in ast.walk(t) if isinstance(n,ast.Name)); return float(eval(compile(t,'x','eval'),{'__builtins__':{}},F))
    except Exception: return None
def right(x,v): return v is not None and (abs(v-x['answer'])<1e-6 if x['whole'] else abs(v-x['answer'])<=.001*abs(x['answer']))      # stricter than ROOM1's 2%: an exact line has no rounding to excuse
def kind(x,s):
    """E1: the try's own set-up, computed without mistakes, gives the right answer. E2: so it does once a slip in units, copying or solving is undone. M: it does not. N: no line that can be computed"""
    a,b=value(s.get('setup')),value(s.get('setup_repaired')); return 'E1' if right(x,a) else 'E2' if right(x,b) else 'N' if a is None else 'M'
def rows(j): return j['sorted'] if isinstance(j,dict) else j
def pack(tries,folder,spare=False):
    X={x['n']:x for x in R.items()}; T=R.load(tries); g=random.Random(2612); S=[]
    for n in sorted({t['n'] for t in T}):
        easy=R.tally(T,n,'alone')[0]>=R.SOLVES
        for arm in('alone','told'):
            I=[i for i,t in enumerate(T) if t['n']==n and t['arm']==arm]; w=[i for i in I if not T[i]['right']]; r=[i for i in I if T[i]['right']]
            if not easy or spare: S+=g.sample(w,min(PER,len(w)))+(g.sample(r,1) if r else [])
    L=[dict(src=i,n=T[i]['n'],text=T[i]['text']) for i in S]+[dict(src='plant %d'%k,n=n,text=t) for k,(n,w,t) in enumerate(PLANT)]; g.shuffle(L); key={}
    for i,q in enumerate(L): key[i]=q['src']; q['id']=i; q['problem']=X[q['n']]['problem']; q['unit']=X[q['n']]['unit']; q['rule']=X[q['n']]['view']; del q['src'],q['n']
    pl=[q for q in L if str(key[q['id']]).startswith('plant')]; re=[q for q in L if q not in pl]; k=len(re)//3; both=pl+re[:k]; A,B=both+re[k:2*k],both+re[2*k:]
    os.makedirs(folder,exist_ok=True); json.dump(key,open(folder+'/key.json','w'))
    for m,Q in((1,A if not spare else L),(2,B if not spare else L)): json.dump(sorted(Q,key=lambda q:q['id']),open(folder+f'/sheet_{m}.json','w'),ensure_ascii=False,indent=1)
    print('tries',len(re),'planted',len(pl),'| sheet 1:',len(A if not spare else L),'sheet 2:',len(B if not spare else L))
def score(tries,folder):
    X={x['n']:x for x in R.items()}; T=R.load(tries); key=json.load(open(folder+'/key.json')); G=[{str(s['id']):s for s in rows(json.load(open(folder+f'/sorted_{m}.json')))} for m in(1,2)]; good=[]
    for m,g in enumerate(G,1):
        p=[(k,PLANT[int(v.split()[1])]) for k,v in key.items() if isinstance(v,str)]; h=[kind(X[q[0]],g[k])==q[1] for k,q in p]; good.append(sum(h)>=7); print(f'sorter {m}: planted tries sorted rightly {sum(h)} of {len(h)}',[(q[0],q[1],kind(X[q[0]],g[k])) for (k,q),o in zip(p,h) if not o])
    both=[k for k in key if k in G[0] and k in G[1] and not isinstance(key[k],str)]; ks=[[kind(X[T[key[k]]['n']],g[k]) for k in both] for g in G]; print('both sorters agree on',sum(a==b for a,b in zip(*ks)),'of',len(both))
    if not all(good): print('SORTING NOT USABLE'); return
    C={}; U={}
    for k,v in key.items():
        if isinstance(v,str): continue
        t=T[v]; q=[kind(X[t['n']],g[k]) for g in G if k in g]; u=[g[k]['rule_used'] for g in G if k in g]; c=q[0] if len(set(q))==1 else 'split'; C.setdefault((t['n'],t['arm'],bool(t['right']),t['ended']),[]).append((c,q)); U.setdefault((t['arm'],bool(t['right'])),[]).append(u[0] if len(set(u))==1 else 'split')
    for arm in('alone','told'):
        for r in(False,True):
            q=[c for (n,a,o,e),l in C.items() if a==arm and o==r for c,_ in l]; print(arm,'right' if r else 'wrong',{w:q.count(w) for w in('E1','E2','M','N','split')},'| METHOD RIGHT, carried out wrongly',q.count('E1')+q.count('E2'),'· METHOD WRONG',q.count('M'),'· CANNOT BE TOLD',q.count('N')+q.count('split'),'| rule used:',{w:U.get((arm,r),[]).count(w) for w in sorted(set(U.get((arm,r),[])))})
    for arm in('alone','told'):
        q=[c for (n,a,o,e),l in C.items() if a==arm and not o and not e for c,_ in l]; print(arm,'of these cut off:',{w:q.count(w) for w in('E1','E2','M','N','split')})
    N=sorted({n for n,*_ in C}); fix=rev=0
    for n in N:
        z={}
        for arm in('alone','told'):
            a,_,m=R.tally(T,n,arm); q=[1.0*sum(x=='E1' for x in w)/len(w) for (k,b,o,e),l in C.items() if k==n and b==arm and not o for _,w in l]; s=a/m if m else 0; z[arm]=8*(s+(1-s)*(sum(q)/len(q) if q else 0))
        ok=z['told']>=R.SOLVES and z['told']>=z['alone']+R.LEAD; fix+=ok; rev+=z['alone']>=R.SOLVES and z['alone']>=z['told']+R.LEAD; print(f"{n:3d} with perfect arithmetic, right of 8 (estimate): alone {z['alone']:.1f}, told {z['told']:.1f}",'WOULD BE USABLE' if ok else '')
    print('with every number computed rightly in both arms: told would lead on',fix,'problems, alone on',rev,'| difference',fix-rev,'->','A CALCULATOR RUN IS WORTH MAKING' if fix-rev>=4 else 'no calculator run on these grounds')
def null(p,q,runs=4000):
    """how often is the difference 4 or more when the rule does nothing: right p of the tries, share q of the wrong ones only sums, the same in both arms"""
    g=random.Random(5); h=0
    for _ in range(runs):
        k=0      # problems where told would lead minus problems where alone would
        for _ in range(24):
            z=[]
            for arm in(0,1): a=sum(g.random()<p for _ in range(8)); w=min(3,8-a); e=sum(g.random()<q for _ in range(w)); z.append(a+(8-a)*(e/w if w else 0))
            k+=(z[1]>=R.SOLVES and z[1]>=z[0]+R.LEAD)-(z[0]>=R.SOLVES and z[0]>=z[1]+R.LEAD)
        h+=k>=4
    return h/runs
def test():
    X={x['n']:x for x in R.items()}
    assert abs(value('0.15*(35/sqrt(80**2+35**2))/(110/sqrt(60**2+110**2))')-X[26]['answer'])<1e-6 and value('__import__("os")') is None and value('sum(x**2 for x in [1,2])')==5 and value(None) is None and value('open("x")') is None
    assert kind(X[26],dict(setup='0.15*(35/sqrt(80**2+35**2))/(110/sqrt(60**2+110**2))'))=='E1' and kind(X[27],dict(setup='3*32.0'))=='M' and kind(X[28],dict(setup='100*0.104551',setup_repaired='1000*0.104551'))=='E2'
    for n,w,t in PLANT: assert not R.right(X[n],R.number(t,X[n]['unit'])),(n,w)
    assert kind(X[27],dict(setup=None))=='N' and kind(X[27],{'setup':'arcsin(3)'})=='N'
    print('false alarms (difference 4 or more although the rule does nothing), right share x sums-only share:',{(p,q):round(null(p,q,1500),2) for p in(.05,.2) for q in(.15,.3,.45,.6,.8)}); print('all right')
if __name__=='__main__': dict(pack=lambda:pack(sys.argv[2],sys.argv[3],sys.argv[4:]==['spare']),score=lambda:score(sys.argv[2],sys.argv[3]),test=test)[sys.argv[1]]()
