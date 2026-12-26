from worlds import *
raw=[]
for b,x in enumerate(PL['batches']):
    ls=[f"{j+1} | {X[i]['name']}." for j,i in enumerate(x)]
    if b==0: ls=['Here are the 13 descriptions:','']+ls
    if b==1: ls=['| '+l+' |' for l in ls]
    if b==2: ls=[l.replace(' | ','. ') for l in ls]
    raw.append(dict(id=f'w_{b+1}',text='\n'.join(ls)))
json.dump(raw,open(B+'raw.json','w')); L.texts(B+'raw.json'); T=json.load(open(L.O+'texts.json')); print('every text at its own situation',sum(t.rstrip('.')==x['name'].rstrip('.') for t,x in zip(T,X)),'of',n,L.O)
print([ (t,x['name']) for t,x in zip(T,X) if t.rstrip('.')!=x['name'].rstrip('.')][:5])
