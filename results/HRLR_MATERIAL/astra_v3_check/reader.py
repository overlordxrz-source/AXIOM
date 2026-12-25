# pool of 150, one true relative; address score and reader score normal, true one higher by d. First place right?
import numpy as np
r=np.random.default_rng(3);N=20000;P=150
def first(d,reader):
    a=r.normal(0,1,(N,P));a[:,0]+=d
    if not reader:return (a.argmax(1)==0).mean()
    top=np.argpartition(-a,10,1)[:,:10];s=r.normal(0,1,(N,P));s[:,0]+=3.5
    v=np.take_along_axis(s,top,1);return (top[np.arange(N),v.argmax(1)]==0).mean()
for n,d in(('ordinary address',2.0),('clearly better address',2.7)):print(n,'alone %.2f'%first(d,False),'| first ten then the same reader %.2f'%first(d,True))
