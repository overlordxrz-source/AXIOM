from worlds import *; from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer; import random
T=[x['name'] for x in X]; A=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform(T); W_=(A@A.T).toarray(); r={'as written (ties for the partner)':[], 'ties half':[]}; zero=0;m=0
for sp in range(4):
    for fo in range(5):
        test=L.split(range(nl),5,random.Random(1000*sp+7))[fo]; te=[i for i in range(n) if law[i] in test]
        for c in C:
            if c['decides'] and c['law'] in test:
                for x,y in((c['a'],c['b']),(c['b'],c['a'])):
                    p=[z for z in te if field[z]!=field[x] and (law[z]!=law[x] or z==y)]; v=W_[x][p]; b=W_[x,y]; m+=1; zero+=b==0; g=(v>b).sum(); e=(v==b).sum()-1
                    r['as written (ties for the partner)'].append(g+1<=5); r['ties half'].append(g+e/2+1<=5)
print({k:round(float(np.mean(v)),3) for k,v in r.items()},'questions',m,'partner overlap exactly 0:',zero)
