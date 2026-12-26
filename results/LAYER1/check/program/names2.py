from worlds import *; from sklearn.feature_extraction.text import TfidfVectorizer
T=[x['name'] for x in X]; F=TfidfVectorizer(token_pattern=r"\b(?:of|in|the|a|an|by|with|to|from|on|at|for|and|between|through|under|against|per|as|is|or|when|its|it|how)\b|[(),:-]").fit_transform(T); K=(F@F.T).toarray(); W_=np.array([len(t.split()) for t in T])
dc=[(c['a'],c['b']) for c in C if c['decides']]; se=np.array([[bool(set(a)&set(b)) for b in EN] for a in EN]); same=(law[:,None]==law[None])&(field[:,None]!=field[None])
own=[K[a,b] for a,b in dc]; oth=[]; g=np.random.default_rng(0)
ctl=[]
for a,b in dc:   # same law, same two sides, but another entry; and any situation of the partner's field from another law by the same author
    z=[K[x,j] for x in(a,b) for j in range(n) if same[x,j] and not se[x,j]]; oth.append(np.mean(z) if z else np.nan)
    ctl.append(np.mean([K[a,j] for j in range(n) if field[j]==field[b] and law[j]!=law[a] and AU[j]==AU[a]]))
own,oth,ctl=map(np.array,(own,oth,ctl)); ok=~np.isnan(oth)
print('71 deciding links, likeness of small words and punctuation in the NAMES: the two written together %.3f | same law, other entry %.3f (paired on %d links: %.3f against %.3f, sign flip p %.4f) | same author and field, other law %.3f (p %.4f)'%(own.mean(),np.nanmean(oth),ok.sum(),own[ok].mean(),oth[ok].mean(),L.flip(own[ok]-oth[ok]),ctl.mean(),L.flip(own-ctl)))
a,b=map(np.array,zip(*dc)); print('length of the two names, correlation %.2f'%np.corrcoef(W_[a],W_[b])[0,1])
for a,b in dc[:12]: print('  ',X[a]['name'],'|',X[b]['name'])
