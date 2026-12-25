from lib import *; t0=time.time()
print('## gap taken apart (bell-curve step on my own right/wrong moments), kinds')
for P,A in((1,1),(1,4)):
    for n,w in(('agent 1: D.6',W1),('D.7',dict(D=.7,T=.1,su=0.)),('D.6, kinds differ in difficulty 10',dict(D=.6,T=.1,su=.1)),('agent 2: D.7 and 10',W2)):
        print(f'{P}x{A} {n:38s}',{c:need(c,P,A,w) for c in 'ACE'},'%.0fs'%(time.time()-t0),flush=True)
print('## identity: sd^2 = arms-disagree - (1-1/A)*asked-twice-disagrees - lead^2 (package - nothing, case A)')
for n,w in(('W1',W1),('W2',W2),('old',WO)):
    rng=np.random.default_rng(7); N=400000; z=rng.standard_normal((N,9)); h=ndtri(np.clip(.45+L('A')+dev('all',.1,z)+w['su']*rng.standard_normal((N,1)),.004,.996))
    p=ndtr((h+w['D']**.5*rng.standard_normal((N,1))+w['T']**.5*rng.standard_normal((N,8)))/(1-w['D']-w['T'])**.5)
    y1,y2=rng.random(p.shape)<p,rng.random(p.shape)<p; x=(y1[:,PA]!=y1[:,no]).mean(); s=((y1[:,PA]!=y2[:,PA]).mean()+(y1[:,no]!=y2[:,no]).mean())/2
    for A in(1,4):
        _,S=moments('A',1,A,w); print(n,'answers',A,'two arms disagree %.3f, same text twice %.3f -> sd %.2f points; direct %.2f'%(x,s,100*(x-(1-1/A)*s-.07**2)**.5,100*(S[PA,PA]+S[no,no]-2*S[PA,no])**.5))
