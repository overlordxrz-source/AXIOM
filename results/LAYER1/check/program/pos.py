# only: how many pool texts share ANY stem with a question's text. The partner is not looked at.
from worlds import *; from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer; import random
T=json.load(open('/Users/overlord/Projects/AXIOM/results/LAYER1/texts.json')); A=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform(T); K=(A@A.T).toarray(); ends={x for c in C for x in(c['a'],c['b'])}; w=[len(t.split()) for t in T]; print('texts',len(T),'words min/median/max',min(w),sorted(w)[len(w)//2],max(w)); m=[]
for sp in range(4):
    for fo in range(5):
        test=L.split(range(nl),5,random.Random(1000*sp+7))[fo]; te=np.array([i for i in range(n) if law[i] in test])
        for x in ends&set(te.tolist()): p=te[(field[te]!=field[x])&(law[te]!=law[x])]; m.append(int((K[x][p]>0).sum()))
print('pool texts with positive overlap per question: min',min(m),'median',int(np.median(m)),'| questions with fewer than 5:',sum(a<5 for a in m),'of',len(m))
