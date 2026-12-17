from lib import *
t0=time.time(); EVEN=(I[:,None]+I)%2==0
p=perm(4501); REL=np.empty((N,N),bool); REL[np.ix_(p,p)]=EVEN
for b in range(4):
    for a,f in (('mid',4300),('rotor',4100)): say(kind='midtable',law=a,body=f+b,**align(load(a,f+b),tab('floormid',4501),4501,cells=REL),t=round(time.time()-t0))
for a,b,s in (('rotor',4104,4501),('rotor',4104,4502),('mid',4307,4502),('rotor',4105,4501)):
    m=load(a,b)
    for j in range(1,10): say(kind='restart',law=a,body=b,target=s,j=j,**align(m,tab('add',s),s,s+5+1000*j),t=round(time.time()-t0))
