import json,re,pickle,collections
from math import comb
import statistics as st
info,seen=pickle.load(open('texts.pkl','rb')); T={x['id']:x for x in json.load(open('../../FAR1/tries.json'))}; B=json.load(open('../../FAR1/blind_reading.json'))
my={}
for l in open('my_reading.before_key.tsv').read().split('\n')[1:]:
    if l: c=l.split('\t'); my[c[0]]=(int(c[1]),int(c[2]),int(c[3]),c[4])
print('ids equal',set(my)==set(B)==set(T),'agree with blind_reading',sum(bool(my[i][0])==B[i] for i in my),'agree with pattern',sum(bool(my[i][0])==T[i]['pattern'] for i in my))
# the mixtures as I read them, by button, u*a+v*b
A={'WGDMQS':dict(AB=(1,-3),CD=(1,-7)),'ZWTHRQ':dict(AC=(12,1),BD=(6,1)),'TLVEQB':dict(AD=(-4,1),BC=(6,1)),'OQPLZH':dict(AB=(4,1),CD=(7,1)),'CEXDLQ':dict(AD=(1,11),BC=(1,5)),'WBSKDG':dict(AB=(11,1),CD=(5,1)),'AFPGJH':dict(AD=(5,1),BC=(2,1)),'RQNXLT':dict(AB=(11,1),CD=(-2,1)),'SHBWFD':dict(AB=(4,1),CD=(5,1)),'ORBUEN':dict(AB=(11,1),CD=(16,1)),'PFIZVA':dict(AB=(8,1),CD=(4,1)),'JAOVKH':dict(AB=(1,9),CD=(1,11))}
for i,q in A.items():
    ok=[(c,all((u*x+v*y-u*a-v*b)%19==0 for (a,b),(x,y) in info[i]['tabs'][c].items())) for cs,(u,v) in q.items() for c in cs]
    print(i,seen[i][2],q,'kept on all 361 entries by',''.join(c for c,o in ok if o))
print('control: a wrong mixture a+b on AFPGJH A',all((x+y-a-b)%19==0 for (a,b),(x,y) in info['AFPGJH']['tabs']['A'].items()))
print('my yes by arm',collections.Counter(seen[i][2] for i in my if my[i][0]))
print('linear/affine, my marks, by arm',collections.Counter(seen[i][2] for i in my if my[i][1]))
print('linear/affine by the word',collections.Counter(seen[i][2] for i in T if re.search('affine|linear',T[i]['text'].lower())))
print('account mentions the note / hint / pendulum / mode',collections.Counter(seen[i][2] for i in T if re.search(r'pendul|\bnote\b|hint|\bmode',T[i]['text'].lower())))
for i in T:
    if seen[i][2]!='own' and (my[i][3]!='-' or my[i][1] or my[i][2]): print(seen[i][2],i,'lin' if my[i][1] else '-','note' if my[i][2] else '-',my[i][3])
