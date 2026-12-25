"""KNOWN1, stage 1. python3 -B known1.py SCRATCH mix|score|test     Rule: research/preregistrations/KNOWN1.md. Written before any list was read.
mix    joins the three lists and the planted entries, in an order drawn by lot, under new numbers -> SCRATCH/m/entries.json (no origin shown), SCRATCH/mix_key.json
score  reads results/KNOWN1/merged.json (list of: id, label, field_a, field_b, own, exact, needs_time, reserved) and prints controls, counts and the verdict"""
import json,random,sys,collections,os
R=os.path.dirname(os.path.abspath(__file__))+'/../../results/KNOWN1/'
MATH={'mathematics','statistics'}
def counts(e): return e['field_a']!=e['field_b'] and not {e['field_a'],e['field_b']}&MATH and e['own']==1 and e['exact']==1 and e['reserved']==0
def score(M,key,out=print):
    lab={key[i]['src']:m['label'] for i,m in M.items() if key[i]['who']=='planted'}
    same=sum(lab[f'S{k}a']==lab[f'S{k}b'] for k in range(1,6)); joined=sum(lab[a] in {lab[b+'a'],lab[b+'b']} for a,b in(('L1','S1'),('L2','S2'),('L3','S3'),('L4','S5')))
    ok=same>=4 and joined<=1; out(f'merger: same rule recognised {same} of 5 (at least 4), look-alikes joined {joined} of 4 (at most 1) ->','counts' if ok else 'DOES NOT COUNT')
    E={i:m for i,m in M.items() if key[i]['who']!='planted'}; C={i:m for i,m in E.items() if counts(m)}
    out('entries',len(E),'by collector',dict(collections.Counter(key[i]['who'] for i in E)),'| labels in all',len({m['label'] for m in E.values()}))
    out('entries that fall out (an entry can have several reasons): same field',sum(m['field_a']==m['field_b'] for m in E.values()),'| a side is mathematics/statistics',sum(bool({m['field_a'],m['field_b']}&MATH) for m in E.values()),'| not for its own sake',sum(m['own']!=1 for m in E.values()),'| not exact',sum(m['exact']!=1 for m in E.values()),'| reserved',sum(m['reserved']!=0 for m in E.values()))
    B=collections.defaultdict(list); [B[m['label']].append(i) for i,m in C.items()]
    strict={m['label'] for m in C.values() if m['needs_time']==0}; wide=set(B); out(f'entries that count {len(C)}; builds, wide {len(wide)}; builds, strict {len(strict)}; builds only with change over time {len(wide-strict)}')
    out('builds named by 1 / 2 / 3 collectors:',[sum(len({key[i]["who"] for i in I})==k for I in B.values()) for k in(1,2,3)],'| largest builds',[(l,len(I)) for l,I in sorted(B.items(),key=lambda x:-len(x[1]))[:6]])
    v='NO VERDICT' if not ok else 'TOO FEW NAMED' if len(strict)<75 else 'STAGE 2'; out('VERDICT of stage 1:',v,'| wide count reaches 75:',len(wide)>=75); return v
if __name__=='__main__':
    S,what=sys.argv[1:3]
    if what=='mix':
        L=[]
        for k in '123':
            for e in json.load(open(f'{S}/{k}/links.json')): L.append((k,str(e['n']),e))
        for e in json.load(open(R+'planted.json')): L.append(('planted',e['id'],e))
        random.Random(20261226).shuffle(L); key={}; out=[]
        for i,(who,src,e) in enumerate(L): key[f'E{i+1:03d}']=dict(who=who,src=src); out.append(dict(id=f'E{i+1:03d}',side_a=e['side_a'],side_b=e['side_b'],pairs=e['pairs'],rule=e['rule']))
        os.makedirs(S+'/m',exist_ok=True); json.dump(out,open(S+'/m/entries.json','w'),indent=0); json.dump(key,open(S+'/mix_key.json','w')); print('entries',len(out),collections.Counter(w for w,_,_ in L))
    if what=='score': score({m['id']:m for m in json.load(open(R+'merged.json'))},json.load(open(R+'mix_key.json')))
    if what=='test':
        def world(n,timeshare,good=True,per=2):
            key={};M={}; base=dict(field_a='physics',field_b='ecology',own=1,exact=1,needs_time=0,reserved=0)
            for k in range(1,6):
                for x in 'ab': i=f'p{k}{x}'; key[i]=dict(who='planted',src=f'S{k}{x}'); M[i]=dict(base,label=f'S{k}' if good or k<3 else i)
            for k in range(1,5): i=f'q{k}'; key[i]=dict(who='planted',src=f'L{k}'); M[i]=dict(base,label=i)
            for b in range(n):
                for c in range(per): i=f'e{b}_{c}'; key[i]=dict(who=str(1+(b+c)%3),src=i); M[i]=dict(base,label=f'b{b}',needs_time=int(b<timeshare*n))
            return score(M,key,lambda *a:None)
        assert world(60,0)=='TOO FEW NAMED'; assert world(80,0)=='STAGE 2'; assert world(120,.5)=='TOO FEW NAMED'; assert world(75,0)=='STAGE 2'; assert world(74,0)=='TOO FEW NAMED'; assert world(200,0,good=False)=='NO VERDICT'; print('six made-up worlds gave the wanted verdict')
