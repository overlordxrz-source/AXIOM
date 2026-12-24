exec(open('cmp.py').read().split("F=load(")[0])
Q=load('q_5*.txt'); g={}
for l in open('qlist.txt'):
    s,i,k,v,c=l.split(); g.setdefault(c,[]).append((int(s),i,int(k),int(v)))
for c,z in g.items():
    print(c,'n',len(z),'v6 by 1500:',sum(v<=1500 for *_,v in z))
    for m,t in((1,'q6'),(0,'k74'),(0,'k60'),(0,'k45')):
        x=[Q[s,f's{i},'+(f's{i}' if m else '0')+','+t][0] or 9999 for s,i,k,v in z]; print('  ',t,'median',st.median(x),'by 1500:',sum(a<=1500 for a in x),'by 2000:',sum(a<=2000 for a in x),'by 4000:',sum(a<=4000 for a in x),'of',len(x))
