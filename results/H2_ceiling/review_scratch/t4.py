import sys,json,time,numpy as np; from rev import *; from experiments.h2_ceiling import new_laws; import experiments.h2_ceiling as H
g3=[0,.3,.6,.9,1.2,1.5,1.8]
TWO3=[[a]*k+[b]*(8-k) for a,b in itertools.combinations(g3,2) for k in range(1,8)]+[[a]*8 for a in g3]
THREE=TWO3+[[a]*i+[b]*j+[c]*(8-i-j) for a,b,c in itertools.combinations(g3,3) for i in range(1,7) for j in range(1,8-i)]
f=open(sys.argv[1]+'/fresh.jsonl','x'); t0=time.time()
for s in range(20):
    for i,(k,l) in enumerate(new_laws(770100+s).items()):
        d=generate(7702000+100*s+i,l); A=lambda mu:act(d['z'],d['beta'],mu); B=broad(d,(0,16))
        V=dict(fixed=A(d['u']),told=A(told(d,l)[0]),broad0=A(B[0]),broad=A(B[16]),scale=A(scale(d,16)),grid=A(gridEB(d,16)),sp=A(spikegrid(d,16)),sg=A(spikegrid(d,16,'gauss')))
        if k[:3]=='exp': V['wide']=A(broad(d,(16,),[round(.2*j,1) for j in range(14)])[16])
        if k[:3]=='exp' and s<12: V['three']=A(H.mixture(d,THREE,(16,))[0])
        pairs=[('told','fixed'),('broad0','fixed'),('broad','fixed'),('broad','broad0'),('scale','fixed'),('broad','scale'),('grid','scale'),('broad','grid'),('grid','broad'),('broad','sp'),('broad','sg'),('sg','scale'),('sp','scale'),('grid','fixed'),('wide','scale'),('wide','broad'),('three','scale'),('three','broad')]
        f.write(json.dumps(dict(s=s,k=k,law=l,r={a+'-'+b:st(V[a]-V[b]) for a,b in pairs if a in V}))+'\n'); f.flush()
print('seconds',time.time()-t0)
