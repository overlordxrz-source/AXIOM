# hits per family, own code. args: list part parts mode   prints family, counts, endings only
import os,re,subprocess,sys,collections,time
D='/usr/share/file/magic'; lst,part,parts,mode=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
T=os.path.abspath(f'm_{mode}'); os.makedirs(T,exist_ok=True)
OPT={'plain':[], 'soft':['-k']+sum((['-e',x] for x in ('cdf','tar','json','csv','elf','compress','text','encoding','tokens','apptype')),[])}[mode]
def strip(f):
    full=[];cut=[];lim=None;n=0
    for l in open(D+'/'+f,encoding='latin1'):
        l=l.rstrip('\n'); full.append(l)
        if not l.strip() or l[0]=='#': cut.append(l); continue
        if l.startswith('!:'):
            if lim is None: cut.append(l)
            continue
        m=re.match(r'(>*)(\S*)',l); d=len(m[1]); c='(' in m[2]; n+=c
        if lim is not None and d>lim: continue
        lim=d if c else None
        if not c: cut.append(l)
    return n,'\n'.join(full)+'\n','\n'.join(cut)+'\n'
def ask(text,name,P):
    q=f'{T}/{name}'; open(q,'w',encoding='latin1').write(text); open(q+'.lst','w').write('\n'.join(P)+'\n')
    r=subprocess.run(['/usr/bin/file',*OPT,'-N','-0','-0','-f',q+'.lst'],capture_output=True,env={'MAGIC':q})
    s=r.stdout.split(b'\0'); out=dict(zip(s[0::2],s[1::2]))
    return out,r.stderr.count(b'\n'),sum(b'ERROR' in v for v in out.values())
P=[p for p in open(lst).read().split('\n') if p]
C='/opt/homebrew/lib/python3.14/site-packages/distlib/w64.exe'
n,a,b=strip('msdos'); x=[ask(t,f'ctrl{part}{i}',[C])[0].get(C.encode()) for i,t in enumerate((a,b,'0\tstring\tQQQQ\tnever\n'))]
assert x[0]!=x[1] and x[2] is not None and x[2]!=x[0], 'CONTROL FAILED'
fam=[f for f in sorted(os.listdir(D)) if strip(f)[0]]
for i,f in enumerate(fam):
    if i%parts!=part: continue
    t=time.time(); n,a,b=strip(f); (x,e,er),(y,e2,er2)=ask(a,f+'.a',P),ask(b,f+'.b',P)
    both=[p for p in P if p.encode() in x and p.encode() in y]; h=[p for p in both if x[p.encode()]!=y[p.encode()]]
    open(f'{T}/{f}.hits','w').write('\n'.join(h))
    ends=collections.Counter(os.path.splitext(p)[1].lower()[:10] or '-' for p in h)
    print('F',f,n,'compared',len(both),'hits',len(h),dict(ends.most_common(8)),'warn',e,e2,'err',er,er2,round(time.time()-t),'s',flush=True)
