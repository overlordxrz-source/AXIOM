"""ROOM1, the step owed after the reading (no gate): on the usable problem 8 new tries told, 8 alone, 8 with an equally long, true but useless rule; seeds moved by 50.
/usr/bin/python3 room_after.py run OUT | read OUT"""
import sys,os,json,time; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import room as R
N=11      # the only usable problem in results/ROOM1/read.txt
USELESS="Each wave reaching the end of a line is reflected with (Z − Z₀)/(Z + Z₀) times its voltage, taken with the load impedance Z and characteristic impedance Z₀ at its frequency. The echo vanishes only where the two are equal, frequency by frequency."      # by a fresh agent without results, 27 December 2026, 00:47
x=next(x for x in R.items() if x['n']==N)
def text(arm): return R.text(x,arm) if arm!='useless' else R.text(dict(x,view=USELESS),'told')
if sys.argv[1]=='run':
    R.rest(start=True); import gen; m,tok=gen.load()
    with open(sys.argv[2],'a') as f:
        for k in (0,2,4,6):
            for a,arm in enumerate(('told','alone','useless')):
                seed=1000*N+{'alone':0,'told':100,'useless':200}[arm]+k+50; R.rest()
                for i,(s,w,d) in enumerate(gen.ask(m,tok,gen.chat(text(arm),R.THINK),2,R.LIMIT,seed)): v=R.number(s,x['unit']) if d else None; f.write(json.dumps(dict(n=N,arm=arm,k=k+i,seed=seed,limit=R.LIMIT,think=R.THINK,words=w,ended=d,value=v,right=R.right(x,v),text=s),ensure_ascii=False)+'\n')
                f.flush(); print(time.strftime('%H:%M'),arm,k,flush=True)
else:
    T=[json.loads(l) for l in open(sys.argv[2])]; print('words of the two rules:',len(x['view'].split()),len(USELESS.split()),'| answer',x['answer'])
    for arm in('told','alone','useless'): q=[t for t in T if t['arm']==arm]; print(arm,'right',sum(t['right'] for t in q),'of',len(q),'| without an answer',sum(t['value'] is None for t in q),'| cut off',sum(not t['ended'] for t in q),[t['value'] for t in q])
    print('doubtful:',[(i,t['arm'],t['value']) for i,t in enumerate(T) if R.doubtful(t,x)])
