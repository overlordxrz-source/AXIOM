exec(open('price.py').read().split('bad=0')[0])
import statistics as S
for N in (25,50,100,200,400,800,1600):
    a=[];b=[];f=[]
    for s in (101,102,103,104,105):
        W=worlds(N,4,s); b.append(sum(both(w)[0] for w in W)/8); 
        if N<=200: a.append(sum(allpairs(w)[0] for w in W)/8); f.append(a[-1]/sum(N*N*comp(w)[1]*4*1.0/4/2 for w in W))
    print(N,'all pairs per question',round(S.mean(a)) if a else '-','both ends per question',round(S.mean(b)),'of which fixed',round(961*5/8), 'first-hit stop / full N^2 work',round(S.mean(f),2) if f else '-')
