# wider definition: places that depend on an earlier answer through '(' OR through '&' after a match of variable length. Files outside the 42. counts only
import os,re,sys,runpy,collections
part,parts=int(sys.argv[1]),int(sys.argv[2]); sys.argv=['b2.py','small.lst','0','999','wide' if 0 else 'soft']; g=runpy.run_path('b2.py'); D=g['D']; ask=g['ask']; strip=g['strip']
def stripw(f):
    st={};full=[];cut=[];lim=None;n=0
    for l in open(D+'/'+f,encoding='latin1'):
        l=l.rstrip('\n'); full.append(l)
        if not l.strip() or l[0]=='#': cut.append(l); continue
        if l.startswith('!:'):
            if lim is None: cut.append(l)
            continue
        t=l.split(None,1); m=re.match(r'(>*)(.*)',t[0]); d=len(m[1]); off=m[2]; r=re.split(r'(?<!\\)\s+',t[1].strip() if len(t)>1 else '',maxsplit=2); ty=r[0].split('/')[0]; v=r[1] if len(r)>1 else ''
        var=ty in('search','regex','pstring') or ('string' in ty and v[:1] in('x','>','<','!'))
        c='(' in off or ('&' in off and st.get(d-1,False)); st[d]=c or var; n+=c
        if lim is not None and d>lim: continue
        lim=d if c else None
        if not c: cut.append(l)
    return n,'\n'.join(full)+'\n','\n'.join(cut)+'\n'
fam=[f for f in sorted(os.listdir(D)) if stripw(f)[0] and not strip(f)[0]]
P=[p for p in open('samples.lst').read().split('\n') if p]
if part==0: print('files outside the 42 with a dependent place',len(fam),flush=True)
for i,f in enumerate(fam):
    if i%parts!=part: continue
    n,a,b=stripw(f); x,e,er=ask(a,f+'.wa',P); y,e2,er2=ask(b,f+'.wb',P); h=[p for p in P if x.get(p.encode())!=y.get(p.encode())]
    print('X',f,n,'hits',len(h),dict(collections.Counter(os.path.splitext(p)[1].lower()[:10] or '-' for p in h).most_common(4)),'err',er,er2,'warn',e,e2,flush=True)
