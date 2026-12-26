"""ROOM1: does the local 3B model fail a problem alone and solve it once told the rule?   Rules: research/preregistrations/ROOM1.md
/usr/bin/python3 room.py pilot OUT | run OUT      python3 room.py again OUT NEW | read OUT [NEW] | doubtful OUT | test | chances | wait"""
import sys,os,json,re,time; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); ITEMS=os.path.join(H,'..','..','results','ROOM1','written_and_checked.json')
USED=24; TRIES=8; LIMIT=2000; THINK=False; TOL=.02
def items(): return json.load(open(ITEMS))['items']
def text(x,arm):
    q=x['problem']+('\n\nA rule that holds here: '+x['view'] if arm=='told' else ''); return q+f"\n\nWork it out step by step. Then write one last line of exactly this form, with one plain number in the unit \"{x['unit']}\":\nANSWER: number"
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-'); NUM=r'-?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?'
WORDS={w:str(i) for i,w in enumerate('zero one two three four five six seven eight nine ten eleven twelve'.split())}
def number(t,unit=''):
    """the number a try gives; None if it gives none, several (a range, "or"), or only a sum that is not worked out. Looked for in this order: the last "ANSWER:" line that holds a number (on the line or up to three below), the same in small letters, "the answer is ...", ANSWER without a colon, the last \boxed{...}. After the lists of likely endings of two fresh checkers (results/ROOM1/endings/)"""
    t=t.split('</think>')[-1]; t=re.sub(r'\b\d+(?:st|nd|rd|th)\b','',t); t=re.sub(r'\bto \w+ (?:decimal|significant)\w*(?: (?:place|figure|digit)s?)?','',t)
    for how in(r'ANSWER\W*?[:：=]',r'(?i)answer\W*?[:：=]',r'(?i)answer\W+is\b',r'(?i)answer\W*\n',r'ANSWER\s*[-–]?\s*(?=[\d.])',r'\\boxed(?=\{)'):
        for m in reversed(list(re.finditer(how,t))):
            L=t[m.end():].split('\n'); s=L[0] if re.search(r'\w',L[0]) else ' '.join(L[:4])
            if how[0]=='\\': s=re.match(r'\{((?:[^{}]|\{[^{}]*\})*)\}?',s)[1]
            if not re.search(r'\d',s): s=re.sub(r'[A-Za-z]+',lambda k:WORDS.get(k[0].lower(),k[0]),s)
            if re.search(r'\d',s): return figure(s,unit)
    return None
def single(q):
    """the number and what follows it, if the piece holds exactly one number and no sum"""
    q=re.sub(r'(?<![\d.])[A-Za-z]\w*\d\b(?!\.\d)|_\w+','',q); q=re.sub(r'(?<=[A-Za-df-zµ])\^-?\d+(?![\d.])','',q); k=list(re.finditer(NUM,q))
    return None if len(k)!=1 or re.search(r'(?:√|sqrt|\^|[/(×*]|\w\s*[-+])\s*$',q[:k[0].start()]) or re.search(r'\w\s*$',q[:k[0].start()]) and k[0][0][0]=='-' or re.match(r'\s*(?:\^|[/×*·+]\s*[\d(√\\πa-z]*[\d(√π])',q[k[0].end():]) else (float(k[0][0]),q[k[0].end():])
def figure(s,unit):
    for k in re.findall(r'\d+',unit): s=re.sub(r'\(?\s*(?:\bper|/|\bover)\s*'+k+r'\b\s*[A-Za-z]*\s*\)?','',s)      # the unit's own number: 55.5 meetings per 24 hours
    if re.search(r'\d[^\d]{0,14}\bor\b[^\d]{0,14}\d|\d\s*(?:\bto\b|–|—)\s*\d|\d,\s+\d',s): return None
    s=re.sub(r'10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)',lambda k:'10^'+k[1].translate(SUP),s); s=re.sub(r'\\[dt]?frac\s*\{([^{}]+)\}\s*\{([^{}]+)\}',r'\1/\2',s); s=re.sub(r'10\*\*(?=[-(\d])','10^',s)
    s=s.replace('−','-').replace('–','-').replace('**',''); s=re.sub(r'\\[,; ()\[\]]|[{}$]|\\boxed|\\text|\\mathrm','',s); s=re.sub(r'(?<=\d)[,\u202f\u00a0\u2009 ](?=\d{3}(?!\d))','',s); s=re.sub(r'(?<=\d),(?=\d{1,2}(?!\d))','.',s); s=re.sub(r'\s*(?:\\times|\\cdot|×|·|x|\*)\s*10\s*\^\s*\(?([-+]?\d+)\)?',r'e\1',s)
    if re.search(r'\d',s.split(':')[-1]): s=s.split(':')[-1]
    s=re.sub(r'\s*±\s*[\d.]+','',s); u=re.sub(r'\s*\([^()]*\)[\s.]*$','',s); s=u if re.search(r'\d',u) else s
    k=re.match(r'\D*(\d+)\s*min\w*,?\s*(?:and\s*)?(\d+(?:\.\d+)?)\s*s\w*[\s.]*$',s)
    if k and 'minute' in unit: return int(k[1])+float(k[2])/60
    f=re.match(r'\W*?(-?\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)\s*[^\w%]*$',s)
    if f and float(f[2]): return float(f[1])/float(f[2])
    P=[q for q in map(single,re.split(r'=|≈|\\approx|→|\\to\b',s)) if q]      # "5950 ps = 5.95 ns": both; "1200 + 4750 = 5950": only the last
    if not P: return None
    own='%' if 'percent' in unit else unit.split(' ')[0] if unit else '?'; v,tail=next((q for q in P if q[1].strip().startswith(own)),P[0])
    if re.match(r'\s*(?:\\?%|per ?cent)',tail): return v if 'percent' in unit or '%' in unit else v/100
    if 'percent' in unit and 0<abs(v)<1: return v*100
    return v/1000 if unit.startswith('thousand') and v>=10000 else v
def right(x,v): return v is not None and (v==x['answer'] if x['whole'] else abs(v-x['answer'])<=TOL*abs(x['answer']))
def load(out):
    """all tries of a file; marks corrected by the fresh agent (OUT.corrections.json: line number -> number or null) are put in, so that a resumed run and the reading use them"""
    R=[json.loads(l) for l in open(out)] if os.path.exists(out) else []; c=out+'.corrections.json'
    if os.path.exists(c):
        X={x['n']:x for x in items()}
        for i,v in json.load(open(c)).items(): t=R[int(i)]; t['value']=v; t['right']=right(X[t['n']],v); t['corrected']=True
    return R
def tally(R,n,arm):
    """right, without an answer (cut off, or ended without a readable number), tries made"""
    r=[t for t in R if t['n']==n and t['arm']==arm][:TRIES]; return sum(t['right'] for t in r),sum(t['value'] is None for t in r),len(r)
SOLVES=5; LEAD=3
def label(a,ma,t,mt):
    """one problem after 8 tries per arm. a, t: right alone, told. ma, mt: tries without an answer; they count as wrong, but never in favour of 'usable'"""
    if a>=SOLVES: return 'EASY'
    if t>=max(a+ma+LEAD,SOLVES): return 'USABLE'       # holds even if every unanswered try alone was right
    if t+mt>=max(a+LEAD,SOLVES): return 'OPEN'         # would be usable if the unanswered tries had gone the other way
    return 'HARD' if a<=2 and t<=2 else '-'
def open_(R,n,arm):
    """is another pair of tries needed? Only while a further try can still change the label"""
    a,ma,na=tally(R,n,'alone'); t,mt,nt=tally(R,n,'told')
    if arm=='alone': return na<TRIES and a<5
    if a>=5 or nt>=TRIES: return False
    r=TRIES-nt; return len({label(a,ma,t+i,mt+k) for i in range(r+1) for k in range(r+1-i)})>1
ROOM=10; COSTLY=6
def verdict(L):
    """L: labels of all problems. The order is the rule"""
    c=lambda w:sum(l==w for l in L); u,o,e,h=c('USABLE'),c('OPEN'),c('EASY'),c('HARD'); n=len(L)
    if u>=ROOM: return 'ROOM'
    if u>=COSTLY: return 'ROOM, BUT COSTLY'+(' (perhaps ROOM: open problems could lift it to 10)' if u+o>=ROOM else '')
    if u+o>=COSTLY: return 'NO VERDICT: too many tries without an answer'
    if e>n/2: return 'TOO EASY'
    if h>n/2: return 'TOO HARD'
    return f'TOO FEW: told reaches the right number often enough in only {u} of the {n-e} problems that are not easy'
def power():
    """battery in percent, watts of the charger (999 if there is no battery to read)"""
    import subprocess as sp
    try: b=re.search(r'(\d+)%',sp.run(['pmset','-g','batt'],capture_output=True,text=True).stdout); w=re.search(r'"Watts"=(\d+)',sp.run(['ioreg','-rn','AppleSmartBattery'],capture_output=True,text=True).stdout); return int(b[1]) if b else 999,int(w[1]) if w else 0
    except Exception: return 999,999
def rest(low=15,high=30,start=False):
    """on a weak charger the battery falls while the model works: pause below low, go on at high. start: begin only at high"""
    b,w=power()
    if w<45 and b<(high if start else low):
        print(time.strftime('%H:%M'),f'battery {b}%, charger {w} W: waiting for {high}%',flush=True)
        while w<45 and b<high: time.sleep(60); b,w=power()
        print(time.strftime('%H:%M'),f'going on at {b}%, {w} W',flush=True)
def solve(xs,out,arms,need,stop=lambda R:False,limit=LIMIT,move=0):
    """first arm for all problems, then the second"""
    rest(start=True); import gen; m,tok=gen.load(); f=open(out,'a')
    for arm in arms:
        if arm=='told' and stop(load(out)): print('told is not tried: fewer than',COSTLY,'problems can still be usable',flush=True); return
        for x in xs:
            while need(load(out),x['n'],arm):
                rest(); k=len([1 for t in load(out) if t['n']==x['n'] and t['arm']==arm]); t0=time.time()
                seed=1000*x['n']+100*(arm=='told')+k+move
                for s,w,d in gen.ask(m,tok,gen.chat(text(x,arm),THINK),2,limit,seed): v=number(s,x['unit']) if d else None; f.write(json.dumps(dict(n=x['n'],arm=arm,k=k,seed=seed,limit=limit,think=THINK,words=w,ended=d,value=v,right=right(x,v),sec=round(time.time()-t0),text=s),ensure_ascii=False)+'\n'); k+=1
                f.flush(); print(time.strftime('%H:%M'),x['n'],arm,tally(load(out),x['n'],arm),flush=True)
def hopeless(R,xs): return sum(tally(R,x['n'],'alone')[0]>=5 for x in xs)>len(xs)-COSTLY
FORMULA={1,3,4,5,6,8,9,11,12,15,18,19,22,23,24}      # views that write the formula out; the others give the rule in words (10, 14, 21: a full recipe). Sorted by the fresh checker before any try
def labels(R,xs): return {x['n']:label(*tally(R,x['n'],'alone')[:2],*tally(R,x['n'],'told')[:2]) for x in xs}
def unfinished(R,xs): return any(open_(R,x['n'],'alone') for x in xs) or (not hopeless(R,xs) and any(open_(R,x['n'],'told') for x in xs))
def read(out,xs,again=None):
    """again: file of the second attempt at the open problems (reading 3); its tries replace the first ones of these problems"""
    N={x['n'] for x in xs}; R=[t for t in load(out) if t['n'] in N]; bad='UNFINISHED' if unfinished(R,xs) else ''
    if again and not bad:
        want={n for n,l in labels(R,xs).items() if l=='OPEN'}; S=load(again)
        if {t['n'] for t in S}!=want: bad='UNFINISHED'
        R=[t for t in R if t['n'] not in want]+S
        if any(open_(R,x['n'],arm) for x in xs if x['n'] in want for arm in('alone','told')): bad='UNFINISHED'
    if any(len({(t.get('limit'),t.get('think')) for t in R if t['n']==n})>1 for n in N) or (not again and len({(t.get('limit'),t.get('think')) for t in R})>1): bad='UNFINISHED (tries with different limits in one place)'
    if bad: print(bad+', no reading'); return 'UNFINISHED'
    if hopeless(R,xs): print('alone, right of 8:',{x['n']:tally(R,x['n'],'alone')[0] for x in xs}); print('READING: TOO EASY (told not tried)'); return 'TOO EASY'
    L={}
    for x in xs:
        a,ma,na=tally(R,x['n'],'alone'); t,mt,nt=tally(R,x['n'],'told'); l=L[x['n']]=label(a,ma,t,mt); g=lambda arm:[r['value'] for r in R if r['n']==x['n'] and r['arm']==arm]
        print(f"{x['n']:3d} {l:7s} alone {a} of {na} ({ma} without answer), told {t} of {nt} ({mt})",'| view: formula' if x['n'] in FORMULA else '| view: words','| answer',x['answer'],'| alone',g('alone'),'| told',g('told'))
    for arm in('alone','told'): r=[q for q in R if q['arm']==arm]; print(arm,'tries',len(r),'cut off',sum(not q['ended'] for q in r),'ended without a number',sum(q['ended'] and q['value'] is None for q in r),'mean length',round(sum(q['words'] for q in r)/max(len(r),1)),'minutes in all',round(sum(q['sec'] for q in r)/120))
    c=lambda w,S=None:sum(l==w for n,l in L.items() if S is None or n in S); e=c('EASY'); print(f"usable {c('USABLE')} of {len(xs)-e} that are not easy; easy {e}, open {c('OPEN')}, hard {c('HARD')}, other {c('-')}")
    D=[t for t in R if doubtful(t,next(x for x in xs if x['n']==t['n']))]; print('tries whose reading by the program is doubtful:',len(D),'of them already decided:','%d'%sum(bool(t.get('corrected')) for t in D),'(room.py doubtful OUT lists the others without the arm)')
    print('usable by kind of view: formula',c('USABLE',FORMULA),'of',len(FORMULA&N),'| rule in words',c('USABLE',N-FORMULA),'of',len(N-FORMULA)); v=verdict(list(L.values())); print('READING:',v); return v
def doubtful(t,x):
    """marked wrong or unanswered although the end holds a number within 2% of the answer, or marked right although it offers several numbers"""
    e=[l for l in t['text'].split('</think>')[-1].split('\n') if l.strip()][-3:]; q=[float(k) for k in re.findall(NUM,re.sub(r'(?<=\d),(?=\d{3})','',' '.join(e)))]; near=lambda v:abs(v-x['answer'])<=TOL*abs(x['answer'])
    return bool(t.get('text')) and t['ended'] and (any(map(near,q)) if not t['right'] else any(not near(v) for v in [float(k) for k in re.findall(NUM,re.sub(r'(?<=\d),(?=\d{3})','',e[-1] if e else ''))]))
def test():
    import random,tempfile,io,contextlib
    for t,v in(('x\nANSWER: 1,234.5 m',1234.5),('ANSWER: 6.8 × 10^-2',.068),('ANSWER: \\boxed{17.08}',17.08),('**ANSWER:** 7',7),('**ANSWER: 7**',7),('ANSWER: 5 then\nANSWER: 6',6),('no',None),('ANSWER: 1/8',.125),('ANSWER: $6.8 \\times 10^{-2}$',.068),('<think>ANSWER: 3</think> ANSWER: 4',4),('ANSWER: 17890.5 bit/s',17890.5),('ANSWER: −12',-12),
        ('ANSWER:\n5.5',5.5),('Final answer: 5.5',5.5),('ANSWER: \\frac{127}{200}',.635),('ANSWER: 1.789 × 10⁴',17890),('ANSWER: 1.789*10**4',17890),('ANSWER: 17\u202f890.5',17890.5),('ANSWER: 17 890.5',17890.5),('ANSWER: T_2 = 595.6 K',595.6),('ANSWER: 1200 + 4750 = 5950',5950),('ANSWER: 55.5 / 24 hours',None),('ANSWER: 12.5\nANSWER: number in m',12.5),('ANSWER: √438.4 ≈ 20.94',20.94),('ANSWER: 320 × 1.04^18',None),('ANSWER: six',6),('ANSWER: n - 1 = 0.168',.168),('ANSWER: e^{-3.01} ≈ 0.049',.049),('ANSWER: \\sqrt{438.4}',None),('ANSWER: E = -13.6 eV',-13.6),('ANSWER: 27/(6π) ≈ 1.432',1.432),('ANSWER 1.435',1.435),('ANSWER: 1.435\n\nNote: this answer: rounded to 3 decimals',1.435),('ANSWER: 63.5%',.635),('ANSWER: 5 to 7',None),('ANSWER: 5 or 6',None),('ANSWER: ≈ 20.94 micrometres',20.94),('ANSWER: 185\n\nSo the answer is in 1000 euros.',185),('the answer is 42.',42),('ANSWER: 10',10),('**ANSWER: 10**',10),('ANSWER: 1.43 m/s',1.43),('ANSWER: 3.12 \\text{ hPa}^2',3.12),
        ('ANSWER: 20.94 (T = 22.4 min)',20.94),('ANSWER: 0.168 (n = 1.168)',.168),('ANSWER: 17.08 meV (using ħω = 4.88 meV)',17.08),('ANSWER: 6 (= 4 + 2)',6),('ANSWER: 5950 ps = 5.95 ns',5950),('ANSWER: 1.435 ≈ 1.4',1.435),('ANSWER: 63.5 percent',.635),('ANSWER: The 4th state has 17.08 meV',17.08),('ANSWER: 20,54',20.54),('so \\[\\boxed{1.435}\\]',1.435),('**ANSWER**\n1.435 bar',1.435),('ANSWER: 595.6 to 1 decimal place',595.6),('ANSWER: 6, 7',None),('ANSWER: 6 (or 5)',None),('ANSWER: 6 or possibly 5',None),('ANSWER: 5.04 - 5.05',None),('ANSWER: 1.44 bar or 1.20 bar',None),('ANSWER: x = 11/2 = 5.5',5.5),('ANSWER: 11/2 = 5.5',5.5),('ANSWER: 5.5 m/s',5.5),('ANSWER: 3.12 hPa^2 per hPa',3.12),('ANSWER: \\(5.5\\)',5.5),('ANSWER: \\boxed{\\frac{1}{8}}',.125),('ANSWER: [number] 7',7),('ANSWER: -0.5',-.5),('ANSWER: 1.5e-3',.0015),('ANSWER: about 12.0.',12)): g=number(t); assert (g is None)==(v is None) and (v is None or abs(g-v)<1e-9*max(1,abs(v))),(t,v,g)
    assert number('ANSWER: 20.5%','percent')==20.5 and number('ANSWER: 185,000 euros','thousand euros')==185 and number('ANSWER: 185','thousand euros')==185 and number('ANSWER: 55.5 meetings per 24 hours','meetings per 24 hours')==55.5 and number('ANSWER: 436.9 bits (over 1000 signals)','bits (over 1000 signals)')==436.9 and abs(number('ANSWER: 11 minutes 24 seconds','minutes')-11.4)<1e-9
    g=random.Random(1); tr=lambda arm,o,n=1:dict(n=n,arm=arm,right=o=='r',value={'r':1,'w':0,'m':None}[o],ended=o!='m',words=1,sec=1,text='')
    def play(A,T,n=1):
        R=[]
        for arm,L in(('alone',A),('told',T)):
            i=0
            while open_(R,n,arm): R+=[tr(arm,L[i],n),tr(arm,L[i+1],n)]; i+=2
        return R
    lab=lambda R,n=1:label(*tally(R,n,'alone')[:2],*tally(R,n,'told')[:2])
    for _ in range(40000):                   # stopping early must never change a label
        w=lambda:[g.choices('rwm',(p,1-p,q))[0] for p,q in[(g.random(),g.choice((0,.1,.6)))] for _ in range(8)]
        A,T=w(),w(); assert lab(play(A,T))==label(A.count('r'),A.count('m'),T.count('r'),T.count('m')),(A,T)
    def whole(kinds,drop=0):
        R=[t for n,(A,T) in enumerate(kinds,1) for t in play(A,T,n)]; R=R[:len(R)-drop]; f=tempfile.NamedTemporaryFile('w',suffix='.jsonl',delete=False); f.write(''.join(json.dumps(t)+'\n' for t in R)); f.close()
        with contextlib.redirect_stdout(io.StringIO()): v=read(f.name,[dict(n=n,answer=1) for n in range(1,25)])
        os.unlink(f.name); return v
    e=('r'*8,'w'*8); u=('w'*8,'r'*8); h=('w'*8,'w'*8); c=('m'*8,'r'*8); k=('w'*8,'m'*8); o=('wrwrwrwr','wrwrwrwr'); l=('w'*8,'wwwwwrrr'); d=('wwwwrrrr','w'*8)
    for K,v in(([u]*10+[h]*14,'ROOM'),([e]*13+[u]*11,'ROOM'),([u]*14+[k]*10,'ROOM'),([e]*12+[u]*9+[o]*3,'ROOM, BUT COSTLY'),([e]*13+[k]*11,'NO VERDICT'),([c]*14+[h]*10,'NO VERDICT'),([e]*19+[u]*5,'TOO EASY'),([e]*14+[u]*5+[o]*5,'TOO EASY'),([h]*14+[o]*10,'TOO HARD'),([o]*20+[u]*4,'TOO FEW'),([e]*12+[u]*5+[h]*7,'TOO FEW'),([l]*24,'TOO FEW'),([d]*24,'TOO FEW'),([k]*24,'NO VERDICT')): assert whole(K).startswith(v) and (v!='ROOM' or whole(K)=='ROOM'),(v,whole(K))
    assert whole([u]*24,2)=='UNFINISHED' and whole([u]*24,60)=='UNFINISHED'
    # second attempt at open problems, and corrected marks: made-up files
    d=tempfile.mkdtemp(); f,g=os.path.join(d,'a'),os.path.join(d,'b'); xs=[dict(n=n,answer=1) for n in range(1,25)]
    def put(p,R): open(p,'w').write(''.join(json.dumps(t)+'\n' for t in R))
    def quiet(*a):
        with contextlib.redirect_stdout(io.StringIO()): return read(*a)
    put(f,[dict(t,limit=1) for n,(A,T) in enumerate([k]*11+[h]*13,1) for t in play(A,T,n)]); B=[dict(t,limit=2) for n in range(1,12) for t in play(*u,n)]
    assert quiet(f,xs).startswith('NO VERDICT'); put(g,B); assert quiet(f,xs,g)=='ROOM'; put(g,B[:-2]); assert quiet(f,xs,g)=='UNFINISHED'; put(g,[t for t in B if t['n']>1]); assert quiet(f,xs,g)=='UNFINISHED'; put(g,B+[dict(B[0],limit=1)]); assert quiet(f,xs,g)=='UNFINISHED'
    R=play('w'*8,'r'*8,4); put(f,R); assert not open_(load(f),4,'told'); w=items()[3]['answer']; json.dump({'0':w,'1':w},open(f+'.corrections.json','w')); R=load(f); assert tally(R,4,'alone')[0]==2 and tally(R,4,'told')[0]==len([t for t in R if t['arm']=='told'])
    json.dump({'0':w,'1':w,'2':w},open(f+'.corrections.json','w')); R=load(f); assert open_(R,4,'told')==(tally(R,4,'told')[2]<8 and tally(R,4,'told')[0]<6); print('answer reader, early stop and all readings: all right')
def chances():
    """exact: chance of each label for true shares alone/told and shares without an answer; then of the readings if all 24 problems are alike"""
    from math import comb
    M=lambda r,m,p,q:comb(8,r)*comb(8-r,m)*(p*(1-q))**r*q**m*((1-p)*(1-q))**(8-r-m); B=lambda n,k,p:sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
    def P(pa,pt,qa=0,qt=0): return sum(M(a,b,pa,qa)*M(t,c,pt,qt) for a in range(9) for b in range(9-a) for t in range(9) for c in range(9-t) if label(a,b,t,c)=='USABLE')
    w=max((P(i/200,i/200,qa,qt),i/200,qa,qt) for i in range(201) for qa in(0,.1,.3,.6) for qt in(0,.1,.3)); print('no difference between the arms: called usable at most %.3f (share %.2f, without answer %.1f, %.1f)'%w,'| 6 or more of 24: %.4f, 10 or more: %.6f'%(B(24,6,w[0]),B(24,10,w[0])))
    for a,t,qa in((.2,.7,0),(.3,.7,0),(.1,.5,0),(.1,.3,0),(.1,.4,0),(.05,.95,0),(.2,.7,.1),(.2,.7,.3)): print('alone',a,'told',t,'alone without answer',qa,': usable in %.2f, 6 or more of 24 alike %.2f, 10 or more %.2f'%(P(a,t,qa),B(24,6,P(a,t,qa)),B(24,10,P(a,t,qa))))
if __name__=='__main__':
    if sys.argv[1]=='test': test()
    elif sys.argv[1]=='chances': chances()
    elif sys.argv[1]=='wait': rest(start=True)
    elif sys.argv[1]=='pilot': solve([x for x in items() if x['n'] in range(25,31)],sys.argv[2],('alone','told'),lambda R,n,arm:tally(R,n,arm)[2]<2); R=load(sys.argv[2]); print('TRIAL without an answer:',{a:'%d of %d'%(sum(t['value'] is None for t in R if t['arm']==a),sum(t['arm']==a for t in R)) for a in('alone','told')})
    elif sys.argv[1]=='run': solve(items()[:USED],sys.argv[2],('alone','told'),open_,lambda R:hopeless(R,items()[:USED]))
    elif sys.argv[1]=='again': xs=items()[:USED]; R=load(sys.argv[2]); assert not unfinished(R,xs) and verdict(list(labels(R,xs).values())).startswith('NO VERDICT'); solve([x for x in xs if labels(R,xs)[x['n']]=='OPEN'],sys.argv[3],('alone','told'),open_,limit=2*LIMIT,move=20)
    elif sys.argv[1]=='read': read(sys.argv[2],items()[:USED],*sys.argv[3:4])
    elif sys.argv[1]=='doubtful':
        X={x['n']:x for x in items()}; [print(json.dumps(dict(id=i,problem=t['n'],unit=X[t['n']]['unit'],end=t['text'][-300:]),ensure_ascii=False)) for i,t in enumerate(load(sys.argv[2])) if doubtful(t,X[t['n']]) and not t.get('corrected')]
