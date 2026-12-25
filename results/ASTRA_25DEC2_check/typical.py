"""Ordinary tables: field B = field A with every cost changed a little; only pairs with the same winner at all 231 prices.  How large is the loss between the prices?  python3 typical.py"""
import sys; sys.path.insert(0,'results/ASTRA_25DEC2_check'); exec(open('results/ASTRA_25DEC2_check/range.py').read().split("if __name__=='__main__':")[0])
R=np.random.default_rng(4); G=np.array(GR)/20.
for kind,W in(('spread1',8),('spread3',16),('trade',12)):
    LP=np.exp(W*(G-1/3)); out=[]; tried=0
    while len(out)<150 and tried<200000:
        tried+=1; Z=R.normal(size=(3,3)); Z=Z-Z.mean(1,keepdims=True) if kind=='trade' else Z; C=np.exp({'spread1':1,'spread3':3,'trade':2}[kind]*Z); C/=np.exp(np.log(C).mean(0)); s=10**R.uniform(-2,0); D=C*np.exp(s*R.normal(size=(3,3))); w=(LP@C.T).argmin(1)
        if len(set(w))<3 or (w!=(LP@D.T).argmin(1)).any(): continue
        out.append(loss_range([[F(float(v)) for v in r] for r in C],[[F(float(v)) for v in r] for r in D],W,2001)[0])
    q=np.array(out); print('%-8s W %2d pairs with 231 equal winners %d (of %d tried) | largest extra cost inside the range: median %.1f%%, 95%% of pairs below %.0f%%, largest %.0f%%'%(kind,W,len(q),tried,100*np.median(q),100*np.quantile(q,.95),100*q.max()),flush=True)
