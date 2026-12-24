# counts only, never rule text. families = file names
import os,re,collections
D='/usr/share/file/magic'; fs=sorted(os.listdir(D)); print('directory entries',len(fs),'regular',sum(os.path.isfile(D+'/'+f) for f in fs))
tot=0;kind=collections.Counter();paren={};amp={};names={};uses=collections.defaultdict(set);withq=0;xval=0;ampdep=ampconst=0;ampdepfiles=set();ind=set();empty=[]
KW={'name','use','default','clear','indirect'}
xq=0
for f in fs:
    p=D+'/'+f
    if not os.path.isfile(p): continue
    n=0; stack=[]
    for l in open(p,encoding='latin1'):
        l=l.rstrip('\n')
        if not l.strip() or l[0]=='#' or l.startswith('!:'): continue
        t=l.split(None,1); m=re.match(r'(>*)(.*)',t[0]); d=len(m[1]); off=m[2]
        if not re.match(r'[&(\d\-]',off): kind['unparsed']+=1; continue
        n+=1; r=re.split(r'(?<!\\)\s+',t[1].strip() if len(t)>1 else '',maxsplit=2)
        ty=re.split(r'[/&%+\-*^|~]',r[0])[0].lstrip('u') if r[0] not in('use',) else 'use'
        ty0=r[0].split('/')[0]
        tk=ty0 if ty0 in KW else ('variable' if ty0 in('search','regex','pstring','string','ustring','string16','lestring16','bestring16') and ty0 in('search','regex','pstring') else 'fixed')
        kind[tk]+=1
        isx=len(r)>1 and r[1]=='x' and tk not in KW
        xq+=isx
        if ty0=='name' and len(r)>1: names.setdefault(r[1],set()).add(f)
        if ty0=='use' and len(r)>1: uses[r[1].lstrip('\\').lstrip('^')].add(f)
        if ty0=='indirect': ind.add(f)
        stack=stack[:d]
        dep = '(' in off or tk in('variable','name') 
        anc=any(stack)
        if '(' in off: paren[f]=paren.get(f,0)+1
        if '&' in off: amp[f]=amp.get(f,0)+1
        if '&' in off and '(' not in off:
            if anc: ampdep+=1; ampdepfiles.add(f)
            else: ampconst+=1
        stack.append(dep or ('&' in off and anc) )
        while len(stack)<=d: stack.append(False)
    tot+=n; withq+=n>0
    if not n: empty.append(f)
print('question lines',tot,'files with any',withq,'files without',empty)
print('kinds',dict(kind),'value always true',xq)
print('( lines',sum(paren.values()),'files',len(paren),'| & lines',sum(amp.values()),'files',len(amp),'| union files',len(set(paren)|set(amp)))
print('& without ( : with data-dependent ancestor',ampdep,'constant',ampconst)
print('files with truly computed place',len(set(paren)|ampdepfiles))
cross=[(sorted(names.get(k,{'?'})),sorted(v-names.get(k,set()))) for k,v in uses.items() if v-names.get(k,set())]
print('named blocks used from another file',len(cross)); print(cross)
print('families with ( that use indirect',sorted(set(paren)&ind),'other indirect files',sorted(ind-set(paren)))
print(sorted(paren),len(paren))
