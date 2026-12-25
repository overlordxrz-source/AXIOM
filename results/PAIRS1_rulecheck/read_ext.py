import sys
from collections import Counter
for f in('ext_3_8.txt','ext_3_5.txt','ext_2_8.txt'):
    try: Y=[l.split() for l in open(f) if l[:2]=='Y ']; done=any(l.startswith('finished') for l in open(f))
    except FileNotFoundError: continue
    N={'0':'nothing','1':'one','2':'pair'}; print(f,'finished' if done else 'NOT FINISHED')
    for k in '012':
        y=[(int(w[4]),int(w[6])) for w in Y if w[2]==k]; print('   label %-8s loops %d | loops with an accepted choice refuted by a further piece of MIN+1 or MIN+2 items %d | loops that lose every accepted choice %d | accepted choices %d, refuted %d'%(N[k],len(y),sum(b>0 for a,b in y),sum(a==b for a,b in y),sum(a for a,b in y),sum(b for a,b in y)))
