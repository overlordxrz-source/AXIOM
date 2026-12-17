import lib2; from lib2 import *
EVEN=(I[:,None]+I)%2==0; p=perm(4501); REL=np.empty((N,N),bool); REL[np.ix_(p,p)]=EVEN
for b in range(4600,4604): say(kind='midtable',law='untrained',body=b,**align(load('untrained',b),tab('floormid',4501),4501,cells=REL))
lib2.CAP=8000
for b in (4303,4307): say(kind='long',law='mid',body=b,**align(load('mid',b),tab('add',4502),4502))
