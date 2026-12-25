# exploding programs in whole numbers of unlimited size: how many classes, how many of them are the same as a listed loop or as a loop without a helper?   explode.py dev|wide PREFIX   (no labels)
import sys,re,time
sys.setrecursionlimit(10000)
fam,pre=sys.argv[1:3]; IT,G=([0,1],8) if fam=='dev' else ([-1,0,1,2],6)
def W(o,a,b):
    if o=='eq': return 1 if a==b else 0
    if o in('add','mul'):
        if a is None or b is None: return None
        return a+b if o=='add' else a*b
    if a is None: return b
    if b is None: return a
    return a if o=='els' else (a if a>=b else b) if o=='max' else (a if a<=b else b)
def comp(s,names):
    "text to a python function of (v,x,h)"
    t=re.findall(r'\w+|[(),]',s); i=[0]
    def e():
        n=t[i[0]]; i[0]+=1
        if i[0]<len(t) and t[i[0]]=='(':
            i[0]+=1; a=e(); i[0]+=1; b=e(); i[0]+=1; return 'W(%r,%s,%s)'%(n,a,b)
        return {'none':'None'}.get(n,names.get(n,n))
    return eval('lambda v,x,h:'+e(),{'W':W})
val=lambda s:None if s=='none' else int(s)
def prog(l):
    h0=None; hf=None; b=l
    if ' | ' in l: a,b=l.split(' | '); p,q=a.split('; h<-'); h0=val(p[2:]); hf=comp(q,{'h':'v'})
    p,q=b.split('; v<-'); return val(p[2:]),comp(q,{}),h0,hf
def run(l):
    "answers on all lists, shorter first"
    v0,f,h0,hf=prog(l); lev=[(v0,h0)]; out=[[v0]]
    for d in range(G):
        lev=[(f(v,x,h),hf(h,x,None) if hf else None) for v,h in lev for x in IT]; out.append([v for v,_ in lev])
    return out
def part(vals):
    m={}; return tuple(m.setdefault(v,len(m)) for v in vals)
t=time.time(); P=[l.rstrip('\n') for l in open(pre+'.explode')]; cl={}; ans={}
for l in P:
    o=run(l); y=[v for d in o[3:] for v in d]; k=part(y); cl.setdefault(k,[]).append(l); ans.setdefault(k,set()).add(hash(tuple(v for d in o for v in d)))
def fp(r):
    M=2**64-1; a=0x243F6A8885A308D3; b=0x13198A2E03707344
    for x in r:
        a=((a^(x+1))*0xFF51AFD7ED558CCD)&M; a^=a>>32; b=((b+x+7)*0xC4CEB9FE1A85EC53)&M; b^=b>>29
    return '%016x%016x'%(a,b)
listed={l.split('\t')[0]:l.rstrip('\n').split('\t')[5] for l in open(pre)}
free={}; fv=set()
for l in open(pre+'.freebig'):
    l=l.rstrip('\n'); o=run(l); free.setdefault(part([v for d in o[3:] for v in d]),l); fv.add(hash(tuple(v for d in o for v in d)))
both=[(c[0],listed[fp(k)]) for k,c in cl.items() if fp(k) in listed]
print(fam,'exploding programs',len(P),'| classes told apart in exact numbers',len(cl),'| constant',sum(max(k)==0 for k in cl))
print('classes that are the same loop (same partition) as one of the',len(listed),'listed loops:',len(both)); [print('   ',a,'  =  ',b) for a,b in both]
print('classes with the same partition as an exploding loop without helper:',sum(k in free for k in cl),'| with exactly its answers on all lists:',sum(any(h in fv for h in ans[k]) for k in cl)); [print('   ',c[0],'  =  ',free[k]) for k,c in cl.items() if k in free][:0]
open(pre+'.explode.classes','w').write('\n'.join('%s\t%d\t%s\t%s'%(fp(k),len(c),'listed' if fp(k) in listed else 'free' if k in free else '-',c[0]) for k,c in cl.items())+'\n'); print('%.0f s'%(time.time()-t))
