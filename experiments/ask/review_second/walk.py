# sample by first 4 bytes AND by ending; system and program folders only
import os,collections,sys,time
seen=collections.Counter();L=[];n=0;t=time.time()
rare={}
for top in ('/usr','/bin','/sbin','/System/Library','/Library','/opt/homebrew','/Applications'):
    for r,d,fs in os.walk(top):
        for x in fs:
            p=os.path.join(r,x)
            if '\n' in p or '\\' in p: continue
            try:
                if os.path.islink(p) or not os.path.isfile(p) or os.path.getsize(p)<16: continue
                with open(p,'rb') as h: s=h.read(4)
            except OSError: continue
            n+=1; e=os.path.splitext(x)[1].lower()[:12]
            a=('s',s); b=('e',e,top); c=('se',s,e)
            txt=all(32<=z<127 or z in(9,10,13) for z in s)
            if seen[b]<20 or (seen[a]<40 and seen[c]<10): 
                if txt and seen[b]>=20 and seen[a]>=8: continue
                L.append(p)
                for k in(a,b,c): seen[k]+=1
    print(top,n,len(L),round(time.time()-t),flush=True)
open('samples.lst','w').write('\n'.join(L))
print('files looked at',n,'samples',len(L))
