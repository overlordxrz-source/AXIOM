# do listed fixed points lie on one line of a hidden mixture? (a slice of the hidden structure on the page, not recognised)
import re,json,pickle
info,seen=pickle.load(open('texts.pkl','rb')); T={x['id']:x for x in json.load(open('../../FAR1/tries.json'))}
for i,x in T.items():
    t=x['text']; tabs=info[i]['tabs']; ks={k[0][1] for p,k in info[i]['kept'].values()}
    fp={}
    for c,a,b,u,v in re.findall(r'([A-D])\((\d+),(\d+)\)=\((\d+),(\d+)\)',t):
        a,b,u,v=map(int,(a,b,u,v))
        if (a,b)==(u,v): fp.setdefault(c,set()).add((a,b))
    if i=='XZMKTW': fp={'D':{(10,16),(15,15),(2,10),(13,4),(3,6),(1,14),(0,18)},'C':{(13,17),(16,5)}}
    for c,s in fp.items():
        n=info[i]['kept'][c][1][0][1]; o=(ks-{n}).pop()
        real=all(tabs[c][z]==z for z in s); total=sum(tabs[c][z]==z for z in tabs[c])
        print(seen[i][2],i,c,'listed fixed points',len(s),'really fixed',real,'values of the mixture this button moves (a+%db):'%o,sorted({(a+o*b)%19 for a,b in s}),'| all fixed points of the button',total)
# commuting pairs in ZMXRUE's world, and are any claims of non-permutation true
t=info['ZMXRUE']['tabs']; 
for p,q in ('AB','AC','AD','BC','BD','CD'): print('ZMXRUE',p+q,'commute on',sum(t[q][t[p][z]]==t[p][t[q][z]] for z in t[p]),'of 361; at start',t[q][t[p][(18,16)]]==t[p][t[q][(18,16)]])
