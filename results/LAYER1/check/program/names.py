import sys; from worlds import *
import re,collections
# likeness of NAMES only (no states, no texts): pairs of one law, other field: same entry / same author other entry / other author / and shuffled baseline
from sklearn.feature_extraction.text import TfidfVectorizer
T=[x['name'] for x in X]; EE=[set(e) for e in EN]; same=(law[:,None]==law[None])&(field[:,None]!=field[None]); iu=np.triu_indices(n,1)
se=np.array([[bool(EE[i]&EE[j]) for j in range(n)] for i in range(n)]); sa=AU[:,None]==AU[None]
def feats(kind):
    if kind=='stems': from match1 import stems; return TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform(T)
    if kind=='char3-5': return TfidfVectorizer(analyzer='char_wb',ngram_range=(3,5),sublinear_tf=True).fit_transform(T)
    if kind=='function words+punct': return TfidfVectorizer(token_pattern=r"\b(?:of|in|the|a|an|by|with|to|from|on|at|for|and|between|through|under|against|per|as|is|or|when|its|it|how)\b|[(),:-]",use_idf=True).fit_transform(T)
for k in('stems','char3-5','function words+punct'):
    M=feats(k); K=(M@M.T).toarray(); g=lambda m:K[iu][m[iu]].mean(); print('%-22s same entry %.3f | same author, other entry %.3f | other author %.3f || other law: same author %.3f other author %.3f'%(k,g(same&se),g(same&~se&sa),g(same&~se&~sa),g((law[:,None]!=law[None])&(field[:,None]!=field[None])&sa),g((law[:,None]!=law[None])&(field[:,None]!=field[None])&~sa)))
L_=np.array([len(t.split()) for t in T]); c=lambda m:np.corrcoef(L_[iu[0]][m[iu]],L_[iu[1]][m[iu]])[0,1]; print('correlation of name LENGTH: same entry %.2f, same author other entry %.2f, other author %.2f'%(c(same&se),c(same&~se&sa),c(same&~se&~sa))); print('words per name by author',[round(L_[AU==a].mean(),1) for a in(1,2,3)])
print('pairs',(same&se)[iu].sum(),(same&~se&sa)[iu].sum(),(same&~se&~sa)[iu].sum())
print('laws with a pair from two entries',len({law[i] for i,j in zip(*np.where(same&~se))}),'from two authors',len({law[i] for i,j in zip(*np.where(same&~sa))}),'of',nl)
dc=[c for c in C if c['decides']]; print('deciding links: same entry',sum(se[c['a'],c['b']] for c in dec) if 0 else sum(bool(se[c['a'],c['b']]) for c in dc),'of',len(dc))
# do deciding links have other partners in the pool from other entries
o=[sum((law[z]==c['law'])&(field[z]!=field[x])&(z!=y)&(not se[x,z]) for z in range(n)) for c in dc for x,y in((c['a'],c['b']),(c['b'],c['a']))]; print('tested sides with a further partner from another entry',sum(v>0 for v in o),'of',len(o))
