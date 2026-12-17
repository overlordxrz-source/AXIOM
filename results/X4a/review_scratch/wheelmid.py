from lib import *
EVEN=(I[:,None]+I)%2==0; p=perm(4501); REL=np.empty((N,N),bool); REL[np.ix_(p,p)]=EVEN
for law in ('diff','neg'):
    for b in range(4100,4104):
        m,c,n=source(law,b); say(kind='midtable',law=law,body=b,comp=c,**align(m,tab('floormid',4501),4501,cells=REL))
