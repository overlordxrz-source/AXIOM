"""copy of layer1, training untouched; besides the written partner the program also scores the best partner from ANOTHER entry whose name shares no stem (written partner and all others of the law left out of the pool)"""
s=open('w/experiments/layer/layer1.py').read()
s=s.replace("for x,y,c,_ in q: p=[i for i,z in enumerate(te) if field[z]!=field[x] and (law[z]!=law[x] or z==y)]; v=M[at[x]]; D[c,x]=(sum(v[i]>v[at[y]] for i in p)+1,len(p))",
"for x,y,c,_ in q:\n            Y=[i for i,z in enumerate(te) if law[z]==law[x] and field[z]!=field[x] and not SE[x,z] and not N[x]&N[z]]; p=[i for i,z in enumerate(te) if field[z]!=field[x] and law[z]!=law[x]]; v=M[at[x]]\n            if Y: D[c,x]=(sum(v[i]>max(v[j] for j in Y) for i in p)+1,len(p)+1)")
s=s.replace("dec={c['card'] for c in G[3] if c['decides']}","dec={c['card'] for c in G[3] if c['decides']}&{c for o,_,_ in Z for c,_ in o['trained']}").replace("every={c['card'] for c in G[3]}","every={c for o,_,_ in Z for c,_ in o['trained']}")
open('layer1_other.py','w').write(s); print(s.count('SE[x,z]'),s.count("o['trained']}"))
