# how many & lines are data dependent, parent rule precise; counts only
import os,re,collections
D='/usr/share/file/magic'
def run(name_dep):
    dep=const=par=both=nonq=0;F=set()
    for f in sorted(os.listdir(D)):
        st={}
        for l in open(D+'/'+f,encoding='latin1'):
            l=l.rstrip('\n')
            if not l.strip() or l[0]=='#' or l.startswith('!:'): continue
            t=l.split(None,1); m=re.match(r'(>*)(.*)',t[0]); d=len(m[1]); off=m[2]
            r=re.split(r'(?<!\\)\s+',t[1].strip() if len(t)>1 else '',maxsplit=2); ty=r[0].split('/')[0]; v=r[1] if len(r)>1 else ''
            var = ty in('search','regex','pstring') or ('string' in ty and v[:1] in('x','>','<','!')) or (ty=='name' and name_dep)
            base=st.get(d-1,False) if '&' in off else False
            placedep='(' in off or base
            if '(' in off: par+=1; F.add(f)
            elif '&' in off:
                if base: dep+=1; F.add(f)
                else: const+=1
            if ('(' in off or '&' in off) and ty in('name','use','default','clear','indirect'): nonq+=1
            st[d]=placedep or var
    print('named block counts as dependent' if name_dep else 'named block start counts as fixed','| ( ',par,'& dependent',dep,'& constant',const,'total dependent',par+dep,'files',len(F),'| computed-place lines that are use/default/clear/indirect',nonq)
run(True); run(False)
