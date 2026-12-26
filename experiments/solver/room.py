"""ROOM1: does the local 3B model fail a problem alone and solve it once told the rule?   Rules: research/preregistrations/ROOM1.md
/usr/bin/python3 room.py pilot OUT | run OUT      python3 room.py read OUT | test | chances | wait"""
import sys,os,json,re,time; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); ITEMS=os.path.join(H,'..','..','results','ROOM1','written_and_checked.json')
USED=24; TRIES=8; LIMIT=2000; THINK=False; TOL=.02
def items(): return json.load(open(ITEMS))['items']
def text(x,arm):
    q=x['problem']+('\n\nA rule that holds here: '+x['view'] if arm=='told' else ''); return q+f"\n\nWork it out step by step. Then write one last line of exactly this form, with one plain number in the unit \"{x['unit']}\":\nANSWER: number"
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-'); NUM=r'-?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?'
def number(t,unit=''):
    """the number of the last "ANSWER:" line that holds one (on the line or up to three below); None if there is none or if two numbers are offered (a range, "or"). A percent sign counts as 1/100 unless the unit is percent. After the fresh checker's list of likely endings"""
    t=t.split('</think>')[-1]
    for how in(r'(?i)answer\W*?[:：=]',r'(?i)answer\W+is\b'):
        for m in reversed(list(re.finditer(how,t))):
            L=t[m.end():].split('\n'); s=L[0] if re.search(r'\d',L[0]) else ' '.join(L[:4])
            if not re.search(r'\d',s): continue
            if re.search(r'\d\s*(?:\bor\b|\bto\b|–|—)\s*\d',s): return None
            s=re.sub(r'10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)',lambda k:'10^'+k[1].translate(SUP),s); s=re.sub(r'\\[dt]?frac\s*\{([^{}]+)\}\s*\{([^{}]+)\}',r'\1/\2',s); s=re.sub(r'10\*\*(?=[-(\d])','10^',s)
            s=s.replace('−','-').replace('–','-').replace('**',''); s=re.sub(r'\\[,; ]|[{}$]|\\boxed|\\text|\\mathrm','',s); s=re.sub(r'(?<=\d)[,\u202f\u00a0\u2009 ](?=\d{3}(?!\d))','',s); s=re.sub(r'\s*(?:\\times|\\cdot|×|·|x|\*)\s*10\s*\^\s*\(?([-+]?\d+)\)?',r'e\1',s)
            s=next(q for q in reversed(re.split(r'=|≈|\\approx',s)) if re.search(r'\d',q))
            f=re.match(r'\W*?(-?\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)\s*[^\w%]*$',s)
            if f and float(f[2]): return float(f[1])/float(f[2])
            k=re.search(NUM,s); v=float(k[0]); return v/100 if re.match(r'\s*\\?%',s[k.end():]) and 'percent' not in unit and '%' not in unit else v
    return None
def right(x,v): return v is not None and (v==x['answer'] if x['whole'] else abs(v-x['answer'])<=TOL*abs(x['answer']))
def load(out): return [json.loads(l) for l in open(out)] if os.path.exists(out) else []
def tally(R,n,arm):
    """right, without an answer (cut off, or ended without a readable number), tries made"""
    r=[t for t in R if t['n']==n and t['arm']==arm][:TRIES]; return sum(t['right'] for t in r),sum(t['value'] is None for t in r),len(r)
def label(a,ma,t,mt):
    """one problem after 8 tries per arm. a, t: right alone, told. ma, mt: tries without an answer; they count as wrong, but never in favour of 'usable'"""
    if a>=5: return 'EASY'
    if a+ma<=4 and t>=a+ma+3: return 'USABLE'          # holds even if every unanswered try alone was right
    if t+mt>=a+3: return 'OPEN'                        # would be usable if the unanswered tries had gone the other way
    return 'HARD' if t<=2 else '-'
def open_(R,n,arm):
    """is another pair of tries needed? Only while a further try can still change the label"""
    a,ma,na=tally(R,n,'alone'); t,mt,nt=tally(R,n,'told')
    if arm=='alone': return na<TRIES and a<5
    if a>=5 or nt>=TRIES: return False
    r=TRIES-nt; return len({label(a,ma,t+i,mt+k) for i in range(r+1) for k in range(r+1-i)})>1
ROOM=10; DEAR=6
def verdict(L,n=USED):
    """L: labels of all problems. The order is the rule"""
    c=lambda w:sum(l==w for l in L); u,o,e,h=c('USABLE'),c('OPEN'),c('EASY'),c('HARD')
    if u>=ROOM: return 'ROOM'
    if u>=DEAR: return 'ROOM, BUT DEAR'+(' (perhaps ROOM: some problems are open because of tries without an answer)' if u+o>=ROOM else '')
    if u+o>=DEAR: return 'NO VERDICT: too many tries without an answer'
    if e>n/2: return 'TOO EASY'
    if h>n/2: return 'TOO HARD'
    return 'MIXED: the rule helps where it can, but too few problems leave room' if u>=(n-e)/2 else 'THE RULE DOES NOT HELP OFTEN ENOUGH'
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
def solve(xs,out,arms,need,stop=lambda R:False):
    """first arm for all problems, then the second"""
    rest(start=True); import gen; m,tok=gen.load(); f=open(out,'a')
    for arm in arms:
        if arm=='told' and stop(load(out)): print('told is not tried: fewer than',DEAR,'problems can still be usable',flush=True); return
        for x in xs:
            while need(load(out),x['n'],arm):
                rest(); k=len([1 for t in load(out) if t['n']==x['n'] and t['arm']==arm]); t0=time.time()
                for s,w,d in gen.ask(m,tok,gen.chat(text(x,arm),THINK),2,LIMIT,1000*x['n']+100*(arm=='told')+k): v=number(s,x['unit']) if d else None; f.write(json.dumps(dict(n=x['n'],arm=arm,k=k,words=w,ended=d,value=v,right=right(x,v),sec=round(time.time()-t0),text=s),ensure_ascii=False)+'\n'); k+=1
                f.flush(); print(time.strftime('%H:%M'),x['n'],arm,tally(load(out),x['n'],arm),flush=True)
def hopeless(R,xs): return sum(tally(R,x['n'],'alone')[0]>=5 for x in xs)>len(xs)-DEAR
FORMULA={1,3,4,5,6,8,9,11,12,15,18,19,22,23,24}      # views that are a finished formula in the asked field's own quantities; sorted by the fresh checker before any try
def read(out,xs):
    N={x['n'] for x in xs}; R=[t for t in load(out) if t['n'] in N]; stop=hopeless(R,xs)
    if any(open_(R,x['n'],'alone') for x in xs) or (not stop and any(open_(R,x['n'],'told') for x in xs)): print('UNFINISHED, no reading'); return 'UNFINISHED'
    if stop: print('READING: TOO EASY (told not tried)'); return 'TOO EASY'
    L={}
    for x in xs:
        a,ma,na=tally(R,x['n'],'alone'); t,mt,nt=tally(R,x['n'],'told'); l=L[x['n']]=label(a,ma,t,mt); g=lambda arm:[r['value'] for r in R if r['n']==x['n'] and r['arm']==arm]
        print(f"{x['n']:3d} {l:7s} alone {a} of {na} ({ma} without answer), told {t} of {nt} ({mt})",'| view: formula' if x['n'] in FORMULA else '| view: way of seeing','| answer',x['answer'],'| alone',g('alone'),'| told',g('told'))
    for arm in('alone','told'): r=[q for q in R if q['arm']==arm]; print(arm,'tries',len(r),'cut off',sum(not q['ended'] for q in r),'ended without a number',sum(q['ended'] and q['value'] is None for q in r),'mean length',round(sum(q['words'] for q in r)/max(len(r),1)),'minutes in all',round(sum(q['sec'] for q in r)/120))
    c=lambda w,S=None:sum(l==w for n,l in L.items() if S is None or n in S); e=c('EASY'); print(f"usable {c('USABLE')} of {len(xs)-e} that are not easy; easy {e}, open {c('OPEN')}, hard {c('HARD')}, other {c('-')}")
    print('usable by kind of view: formula',c('USABLE',FORMULA),'of',len(FORMULA&N),'| way of seeing',c('USABLE',N-FORMULA),'of',len(N-FORMULA)); v=verdict(list(L.values()),len(xs)); print('READING:',v); return v
def test():
    import random,tempfile,io,contextlib
    for t,v in(('x\nANSWER: 1,234.5 m',1234.5),('ANSWER: 6.8 × 10^-2',.068),('ANSWER: \\boxed{17.08}',17.08),('**ANSWER:** 7',7),('**ANSWER: 7**',7),('ANSWER: 5 then\nANSWER: 6',6),('no',None),('ANSWER: 1/8',.125),('ANSWER: $6.8 \\times 10^{-2}$',.068),('<think>ANSWER: 3</think> ANSWER: 4',4),('ANSWER: 17890.5 bit/s',17890.5),('ANSWER: −12',-12),
        ('ANSWER:\n5.5',5.5),('Final answer: 5.5',5.5),('ANSWER: \\frac{127}{200}',.635),('ANSWER: 1.789 × 10⁴',17890),('ANSWER: 1.789*10**4',17890),('ANSWER: 17\u202f890.5',17890.5),('ANSWER: 17 890.5',17890.5),('ANSWER: T_2 = 595.6 K',595.6),('ANSWER: 1200 + 4750 = 5950',5950),('ANSWER: 55.5 / 24 hours',55.5),('ANSWER: 12.5\nANSWER: number in m',12.5),('ANSWER: 63.5%',.635),('ANSWER: 5 to 7',None),('ANSWER: 5 or 6',None),('ANSWER: ≈ 20.94 micrometres',20.94),('ANSWER: 185\n\nSo the answer is in 1000 euros.',185),('the answer is 42.',42),('ANSWER: 10',10),('**ANSWER: 10**',10),('ANSWER: 1.43 m/s',1.43),('ANSWER: 3.12 \\text{ hPa}^2',3.12)): g=number(t); assert (g is None)==(v is None) and (v is None or abs(g-v)<1e-9*max(1,abs(v))),(t,v,g)
    assert number('ANSWER: 20.5%','percent')==20.5
    g=random.Random(1); tr=lambda arm,o,n=1:dict(n=n,arm=arm,right=o=='r',value={'r':1,'w':0,'m':None}[o],ended=o!='m',words=1,sec=1)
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
    e=('r'*8,'w'*8); u=('w'*8,'r'*8); h=('w'*8,'w'*8); c=('m'*8,'r'*8); k=('w'*8,'m'*8); o=('wrwrwrwr','wrwrwrwr')
    for K,v in(([u]*10+[h]*14,'ROOM'),([e]*13+[u]*11,'ROOM'),([u]*14+[k]*10,'ROOM'),([e]*12+[u]*9+[o]*3,'ROOM, BUT DEAR'),([e]*13+[k]*11,'NO VERDICT'),([c]*14+[h]*10,'NO VERDICT'),([e]*19+[u]*5,'TOO EASY'),([e]*14+[u]*5+[o]*5,'TOO EASY'),([h]*14+[o]*10,'TOO HARD'),([o]*20+[u]*4,'THE RULE'),([e]*12+[u]*5+[h]*7,'THE RULE'),([k]*24,'NO VERDICT')): assert whole(K).startswith(v) and (v!='ROOM' or whole(K)=='ROOM'),(v,whole(K))
    assert whole([u]*24,2)=='UNFINISHED' and whole([u]*24,60)=='UNFINISHED'; print('answer reader, early stop and all readings: all right')
def chances():
    """exact: chance of each label for true shares alone/told and shares without an answer; then of the readings if all 24 problems are alike"""
    from math import comb
    M=lambda r,m,p,q:comb(8,r)*comb(8-r,m)*(p*(1-q))**r*q**m*((1-p)*(1-q))**(8-r-m); B=lambda n,k,p:sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
    def P(pa,pt,qa=0,qt=0): return sum(M(a,b,pa,qa)*M(t,c,pt,qt) for a in range(9) for b in range(9-a) for t in range(9) for c in range(9-t) if label(a,b,t,c)=='USABLE')
    w=max((P(i/200,i/200,qa,qt),i/200,qa,qt) for i in range(201) for qa in(0,.1,.3,.6) for qt in(0,.1,.3)); print('no difference between the arms: called usable at most %.3f (share %.2f, without answer %.1f, %.1f)'%w,'| 6 or more of 24: %.4f, 10 or more: %.6f'%(B(24,6,w[0]),B(24,10,w[0])))
    for a,t,qa in((.2,.7,0),(.3,.7,0),(.1,.5,0),(.1,.3,0),(.05,.95,0),(.2,.7,.1),(.2,.7,.3)): print('alone',a,'told',t,'alone without answer',qa,': usable in %.2f'%P(a,t,qa))
if __name__=='__main__':
    if sys.argv[1]=='test': test()
    elif sys.argv[1]=='chances': chances()
    elif sys.argv[1]=='wait': rest(start=True)
    elif sys.argv[1]=='pilot': solve([x for x in items() if x['n'] in(25,27,29)],sys.argv[2],('alone','told'),lambda R,n,arm:tally(R,n,arm)[2]<2)
    elif sys.argv[1]=='run': solve(items()[:USED],sys.argv[2],('alone','told'),open_,lambda R:hopeless(R,items()[:USED]))
    elif sys.argv[1]=='read': read(sys.argv[2],items()[:USED])
