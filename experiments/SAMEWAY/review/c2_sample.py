"""Point 2: 60 random papers to read, title, first sentence, the sentences that name the method."""
from core import *
D,V=load(); c=db(); r=np.random.default_rng(777).choice(len(D),60,replace=False)
for j,i in enumerate(r):
    d=D[i]; t,a,yr=c.execute("select title,abstract,year from papers where n=?",(d[0],)).fetchone(); s=SENT.split(a); k=[x for x in s if WAYS[d[2]].search(x)]
    print(f"#{j} [{d[2]}] {d[4]} {yr} | {t}\n  FULL: {a[:900]}\n  NAMED: {' // '.join(k)[:420]}\n")
