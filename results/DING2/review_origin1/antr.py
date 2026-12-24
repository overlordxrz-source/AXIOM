import glob,math,collections as C
raw={l.split(' | time')[0] for f in glob.glob('/Users/overlord/Projects/AXIOM/results/DING2/origin1/o*.txt') for l in open(f)}
for f in sorted(glob.glob('tr_5*.txt')):
    for l in open(f): p=l.split(); print(f,p[4],p[6],p[8],'jump',p[p.index('jump')+1],'same as raw:',l.split(' | time')[0] in raw)
P=C.defaultdict(list)
for l in open('prac.txt'): _,s,w,n,lo,v,nm=l.split(); P[s,w].append((int(n),float(lo),float(v),float(nm)))
for k,q in sorted(P.items()):
    print(k,'updates',len(q),'end v %.2f norm start %.1f end %.1f'%(q[-1][2],q[0][3],q[-1][3])); ev=[]
    for t in range(20,len(q)):
        if q[t][2]-q[t-1][2]>.5 and (not ev or t-ev[-1]>15): ev.append(t)
    print('  jumps of v by >.5:',[(q[t][0],round(q[t-1][2],1),round(max(a[2] for a in q[t:t+15]),1),'loss x%.0f'%(max(a[1] for a in q[max(0,t-3):t+10])/min(a[1] for a in q[t-20:t-3]))) for t in ev])
    print('  update:loss/v',' '.join('%d:%.2g/%.1f'%a[:3] for a in q if a[0]%50==0))
D=C.defaultdict(list)
for l in open('dir.txt'):
    p=l.split(); D[tuple(p[1:-4])].append(tuple(p[-4:]))
print('direct phase, update:old weight size(relative)/v/distance moved beyond pure decay (relative)')
for k,q in D.items(): print(k,' '.join('%s:%s/%s/%s'%x for x in q if int(x[0]) in(25,50,100,150,200,300,400,500,700)))
