import json,sys,re
d=sys.argv[1]; C=re.findall(r'^### CARD (\S+)',open(d+'/cards.txt').read(),re.M); A=json.load(open(d+'/answers.json')); F='card a b field_a field_b fields own claim shared sure'.split(); bad=0
FL='physics|chemistry|biology and medicine|brain and mind|ecology|earth and climate|engineering|economics and finance|social science|computing|mathematics|statistics|other'.split('|')
for a in A:
    m=[f for f in F if f not in a]
    if m: print(a.get('card'),'missing',m); bad=1; continue
    if not isinstance(a['card'],str) or a['fields'] not in(0,1,2) or a['own'] not in(0,1) or a['claim'] not in('same','similar','borrowed','none') or not .5<=a['sure']<=1: print(a['card'],'value not allowed'); bad=1
    if a['fields']==2 and (a['field_a'] not in FL or a['field_b'] not in FL): print(a['card'],'field not on the list'); bad=1
if sorted(C)!=sorted(a['card'] for a in A): print('cards do not fit',set(C)^{a['card'] for a in A}); bad=1
print('NOT READY' if bad else 'form is right')
