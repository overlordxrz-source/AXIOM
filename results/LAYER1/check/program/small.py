import sys; from worlds import *
import collections,random; from match1 import stems,Q,clean
from sklearn.feature_extraction.text import TfidfVectorizer
J=L.J; WW=J('KNOWN1/mix_key.json'); s2f=J('KNOWN1/second_to_first.json'); S={s2f[m['id']]:m for m in J('KNOWN1/merged_second.json')}; M={m['id']:m for m in J('KNOWN1/merged.json')}; k=J('KNOWN1/cards2/key.json')
print('1. tested links not exact / own / other-field for the second merger:',[(c['card'],c['decides'],S[k['cards'][c['card']]['entry']]['exact'],S[k['cards'][c['card']]['entry']]['own']) for c in C if not(S[k['cards'][c['card']]['entry']]['exact'] and S[k['cards'][c['card']]['entry']]['own'])])
print('   situations that come only from entries the second merger does not call exact or own',sum(all(not(S[e]['exact'] and S[e]['own']) for e in EN[i]) for i in range(n)))
print('2. deciding links whose two names (as used here) share a stem',[c['card'] for c in C if c['decides'] and N[c['a']]&N[c['b']]],'| not deciding without shared stem',[c['card'] for c in C if not c['decides'] and not N[c['a']]&N[c['b']]])
print('3. calls with two situations of one law',sum(len({law[i] for i in b})<len(b) for b in PL['batches']),'sizes',collections.Counter(map(len,PL['batches'])),'every situation once',sorted(x for b in PL['batches'] for x in b)==list(range(n)))
d=[c for c in C if c['decides']]; cl=collections.Counter(c['law'] for c in d); print('4. deciding cards',len(d),'laws',len(cl),'laws with two',[(PL['laws'][l],v) for l,v in cl.items() if v>1]); print('   one situation in two deciding cards',[i for i,v in collections.Counter(x for c in d for x in(c['a'],c['b'])).items() if v>1])
# ties of the word address with MATCH1's own plain texts of the 206 sides
T=json.load(open(L.R+'MATCH1/texts.json'))['plain']; v=TfidfVectorizer(analyzer=stems,sublinear_tf=True); A=v.fit_transform(T); K=(A@A.T).toarray(); f=np.array([q['field'] for q in Q]); card=[q['card'] for q in Q]; pos=[(K[i][f!=f[i]]>0).sum() for i in range(206)]
print('5. MATCH1 plain texts: positive overlaps per side in the pool min/median',min(pos),int(np.median(pos)),'| partner overlap exactly 0 on',sum(K[i][[j for j in range(206) if card[j]==card[i] and j!=i][0]]==0 for i in range(206)),'of 206 sides')
T=[x['name'] for x in X]; A=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform(T); K=(A@A.T).toarray(); z=[(K[x][field!=field[x]]>0).sum() for c in d for x in(c['a'],c['b'])]; print('   names only: sides with <=4 positives (partner "found" with overlap 0)',sum(a<=4 for a in z),'of',len(z))
# same-law same-field groups
g=collections.Counter((law[i],field[i]) for i in range(n)); s=np.array(list(g.values())); print('6. situations per (law, field): mean %.2f, share of situations in a group of 2 or more %.2f, largest %d'%(s.mean(),s[s>1].sum()/n,s.max()))
tw=[any(L.twins(N,i,[j]) for j in range(n) if j!=i and law[j]==law[i] and field[j]==field[i]) for i in range(n)]; print('   situations with a name-twin of the same law and field',sum(tw),'| of the same law, other field',sum(any(L.twins(N,i,[j]) for j in range(n) if law[j]==law[i] and field[j]!=field[i]) for i in range(n)),'| other law',sum(any(L.twins(N,i,[j]) for j in range(n) if law[j]!=law[i]) for i in range(n)))
print('   examples',[[X[i]['name'] for i in range(n) if (law[i],field[i])==kk] for kk,_ in g.most_common(3)])
print('7. weight of laws in the spread (n-1):',[(PL['laws'][l],int(v)) for l,v in collections.Counter(law.tolist()).most_common(5)],'top ten laws hold %.2f of the weight'%(sum(v-1 for l,v in collections.Counter(law.tolist()).most_common(10))/(n-nl)))
