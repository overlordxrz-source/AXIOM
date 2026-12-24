"""Upper bound on objects: for how many of the 42 families does this Mac hold sample files at all? System and program folders only, never the home folder. Prints family names and counts, no rule text. Up to 6 files per file ending and top folder."""
import os,re,subprocess,collections,sys
D='/usr/share/file/magic'; fam=[]
for f in sorted(os.listdir(D)):
    if any((m:=re.match(r'(>*)(\S+)',l)) and l[0]!='#' and not l.startswith('!:') and '(' in m.group(2) for l in open(os.path.join(D,f),encoding='latin1')): fam.append(f)
seen=collections.Counter(); L=[]
for top in ('/usr','/System/Library','/Library/Developer','/Library/Fonts','/opt/homebrew','/Applications'):
    for r,d,fs in os.walk(top):
        for x in fs:
            p=os.path.join(r,x); e=(os.path.splitext(x)[1].lower()[:12],top)
            if seen[e]>=6 or os.path.islink(p): continue
            try:
                if os.path.getsize(p)<64: continue
            except OSError: continue
            seen[e]+=1; L.append(p)
open('scratch/ask/objects.lst','w').write('\n'.join(L)); print('sample files',len(L),'different endings',len({e[0] for e in seen}),flush=True)
