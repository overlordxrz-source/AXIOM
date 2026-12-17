from lib import *
t0=time.time()
B={}
m,c,n=source('rotor',4102); say(kind='replay',digest=X.digest(m),want='66eb09994599',c=c,ran=n)
q,_=A.body('mid',4307); say(kind='replay',digest=X.digest(q),want='fbedc212b973')
q,_=A.body('rotor',4102); say(kind='replay-registered-path',digest=X.digest(q),want='66eb09994599')
say(kind='check-align',r=align(load('rotor',4102),tab('add',4501),4501),want=.941)
for b in range(4100,4104):
    B['rotor']=load('rotor',b)
    for law in ('diff','neg'): B[law],c,n=source(law,b); say(kind='body',law=law,seed=b,comp=c,ran=n,t=round(time.time()-t0))
    for law,ts in (('diff',('add','sub')),('neg',('add','neg')),('rotor',('sub','neg'))):
        for tk in ts:
            for s in (4501,4502): say(kind='fit',law=law,body=b,table=tk,target=s,**align(B[law],tab(tk,s),s),t=round(time.time()-t0))
