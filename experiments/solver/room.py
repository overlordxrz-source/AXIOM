"""ROOM1: does the local 3B model fail a problem alone and solve it once told the rule?   Rules: research/preregistrations/ROOM1.md
/usr/bin/python3 room.py pilot OUT | run OUT      python3 room.py read OUT | test"""
import sys,os,json,re,time; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); ITEMS=os.path.join(H,'..','..','results','ROOM1','written_and_checked.json')
USED=24; TRIES=8; LIMIT=2000; THINK=False; TOL=.02
def items(): return json.load(open(ITEMS))['items']
def text(x,arm):
    q=x['problem']+('\n\nA rule that holds here: '+x['view'] if arm=='told' else ''); return q+f"\n\nWork it out step by step. Then write one last line of exactly this form, with one plain number in the unit \"{x['unit']}\":\nANSWER: number"
def number(t):
    """the number of the last ANSWER line; None if there is none. Understands 1,234.5 | 6.8e-2 | 6.8 x 10^-2 | \\boxed{6.8} | 1/8"""
    a=re.findall(r'ANSWER\W*?:(.*)',t.split('</think>')[-1])
    if not a: return None
    s=a[-1].replace('\\,','').replace('−','-').replace('–','-').replace('{','').replace('}','').replace('$','').replace('\\boxed',''); s=re.sub(r'(?<=\d),(?=\d{3}\b)','',s); s=re.sub(r'\s*(?:\\times|\\cdot|×|x|\*)\s*10\s*\^?\s*\(?(-?\d+)\)?',r'e\1',s)
    f=re.search(r'(-?\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)',s)
    if f and float(f[2]): return float(f[1])/float(f[2])
    m=re.search(r'-?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?',s); return float(m[0]) if m else None
def right(x,v): return v is not None and (v==x['answer'] if x['whole'] else abs(v-x['answer'])<=TOL*abs(x['answer']))
def load(out): return [json.loads(l) for l in open(out)] if os.path.exists(out) else []
def tally(R,n,arm): r=[t for t in R if t['n']==n and t['arm']==arm][:TRIES]; return sum(t['right'] for t in r),len(r)
def open_(R,n,arm):
    """is another pair of tries needed? Stops as soon as no further try can change what the rules read: easy (alone 5 or more), usable, hard (told at most 2)"""
    a,na=tally(R,n,'alone'); t,nt=tally(R,n,'told')
    if arm=='alone': return na<TRIES and a<5
    if a>=5 or nt>=TRIES: return False
    return not(t>=a+3 or (t+TRIES-nt<a+3 and t>2))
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
def solve(xs,out,arms,need):
    rest(start=True); import gen; m,tok=gen.load(); f=open(out,'a')
    for x in xs:
        for arm in arms:
            while need(load(out),x['n'],arm):
                rest(); k=len([1 for t in load(out) if t['n']==x['n'] and t['arm']==arm]); t0=time.time()
                for s,w,d in gen.ask(m,tok,gen.chat(text(x,arm),THINK),2,LIMIT,1000*x['n']+100*(arm=='told')+k): v=number(s) if d else None; f.write(json.dumps(dict(n=x['n'],arm=arm,k=k,words=w,ended=d,value=v,right=right(x,v),sec=round(time.time()-t0),text=s),ensure_ascii=False)+'\n'); k+=1
                f.flush()
def read(out,xs):
    R=load(out); use=easy=hard=0
    for x in xs:
        a,na=tally(R,x['n'],'alone'); t,nt=tally(R,x['n'],'told'); e=a>=5; u=not e and t>=a+3; h=not e and nt==TRIES and t<=2; use+=u; easy+=e; hard+=h
        print(f"{x['n']:3d} alone {a} of {na}, told {t} of {nt}",'EASY' if e else 'USABLE' if u else 'hard' if h else '-','| answer',x['answer'],'| alone',[r['value'] for r in R if r['n']==x['n'] and r['arm']=='alone'],'| told',[r['value'] for r in R if r['n']==x['n'] and r['arm']=='told'])
    n=len(xs); cut=lambda arm:[not r['ended'] for r in R if r['arm']==arm]
    for arm in('alone','told'): c=cut(arm); w=[r['words'] for r in R if r['arm']==arm]; print(arm,'tries',len(c),'cut off',sum(c),'mean length',round(sum(w)/max(len(w),1)),'seconds in all',sum(r['sec'] for r in R if r['arm']==arm)//2)
    c=cut('told'); print(f'usable {use}, easy {easy}, hard {hard} of {n}'); print('READING:','no verdict, the limit was measured' if c and sum(c)/len(c)>.25 else 'ROOM' if use>=10*n/24 else 'TOO EASY' if easy>n/2 else 'TOO HARD' if hard>n/2 else 'neither: the view does not help often enough')
if __name__=='__main__':
    if sys.argv[1]=='test':
        for t,v in(('x\nANSWER: 1,234.5 m',1234.5),('ANSWER: 6.8 × 10^-2',.068),('ANSWER: \\boxed{17.08}',17.08),('**ANSWER:** 7',7),('ANSWER: 5 then\nANSWER: 6',6),('no',None),('ANSWER: 1/8',.125),('ANSWER: $6.8 \\times 10^{-2}$',.068),('<think>ANSWER: 3</think> ANSWER: 4',4),('ANSWER: 17890.5 bit/s',17890.5),('ANSWER: −12',-12)): assert number(t)==v or abs(number(t)-v)<1e-12,(t,number(t))
        mk=lambda a,t:[dict(n=1,arm='alone',right=i<a) for i in range(8)]+[dict(n=1,arm='told',right=i<t) for i in range(8)]
        import random; g=random.Random(1)
        for _ in range(20000):      # stopping early must never change what is read
            A=[g.random()<.45 for _ in range(8)]; T=[g.random()<g.choice((.2,.5,.8)) for _ in range(8)]; R=[]
            for arm,L in(('alone',A),('told',T)):
                i=0
                while open_(R,1,arm): R+=[dict(n=1,arm=arm,right=L[j]) for j in(i,i+1)]; i+=2
            a,na=tally(R,1,'alone'); t,nt=tally(R,1,'told'); full=(sum(A)>=5,sum(A)<5 and sum(T)>=sum(A)+3,sum(A)<5 and sum(T)<=2 and sum(T)<sum(A)+3); got=(a>=5,a<5 and t>=a+3,a<5 and nt==8 and t<=2 and t<a+3); assert full==got,(A,T,full,got)
        print('answer reader and early stop: all right')
    elif sys.argv[1]=='pilot': solve([x for x in items() if x['n'] in(25,27,29)],sys.argv[2],('alone','told'),lambda R,n,arm:tally(R,n,arm)[1]<2)
    elif sys.argv[1]=='run': solve(items()[:USED],sys.argv[2],('alone','told'),open_)
    elif sys.argv[1]=='read': read(sys.argv[2],items()[:USED])
