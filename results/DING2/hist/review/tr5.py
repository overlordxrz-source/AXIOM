from tr import *
Y=[prac(s,.01,0) for s in range(305,325)]
for m2 in (2,3,14,58,57):
    r=[run(y[1],None,y[3],m2,.006,0,1,1500) for y in Y]; q=[run(y[0],None,y[3],m2,.003,0,1.5,1500) for y in Y]
    seen=len({m2*i%P for i in range(1,9)}&set(range(1,9)))
    print('steps of',m2 if m2<30 else m2-P,'answers of 8 already seen',seen,'| practised median',st.median(r),'scratch',st.median(q),'practised faster',sum(a<b for a,b in zip(r,q)),'slower',sum(a>b for a,b in zip(r,q)),flush=True)
