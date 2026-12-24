# advisor's free check: does the START's power on waves 2..6 say which member wins after practice? (saved p0 states = starting weights)
import torch,numpy as np,re,glob,sys,itertools,random
P=59; FR=np.arange(1,30)*2*np.pi/P; t=np.arange(P); B=np.stack([np.cos(np.outer(FR,t)),np.sin(np.outer(FR,t))],1); B/=np.linalg.norm(B,axis=-1,keepdims=True)
win={}
for l in open('results/DING2/inside/waves.txt'):
    if l.startswith('NO'): break
    m=re.match(r'(\d{3}) .*\|.*\|\s*(\d+):',l)
    if m: win[int(m[1])]=int(m[2])
print('winners',win, 'count of 3,4,5:',[list(win.values()).count(z) for z in (3,4,5)])
def spec(s,p):
    st=torch.load(f'scratch/ding2/states/state{s}_p{p}.pt'); c=st['cyc'].numpy(); return {n:((B@st['net'][n+'.weight'].numpy()[c])**2).sum((1,2)) for n in ('x','out')}
for p,nm in ((0,'starting weights'),(1,'after practice')):
    for f in ('x','out','x*out'):
        hit=0; r=[]
        for s,w in win.items():
            q=spec(s,p); v=q['x']*q['out'] if f=='x*out' else q[f]; c=[3,4,5]; hit+= c[int(np.argmax([v[z-1] for z in c]))]==w; r.append([v[z-1]/v.mean() for z in c]+[w])
        r=np.array(r); d=[np.log(a[1]/a[0]) for a in r]; y=[a[3] for a in r]; A=[u for u,z in zip(d,y) if z==4]; C=[u for u,z in zip(d,y) if z==3]
        auc=np.mean([(a>c)+.5*(a==c) for a in A for c in C]); rnd=random.Random(1); pool=A+C; nul=[]
        for _ in range(4000): rnd.shuffle(pool); a_,c_=pool[:len(A)],pool[len(A):]; nul.append(np.mean([(a>c) for a in a_ for c in c_]))
        print(nm,f,'| strongest of 3,4,5 is the winner in %d of 24 (always 4: %d)'%(hit,list(win.values()).count(4)),'| ranking of 4-winners over 3-winners by log power ratio: %.2f (chance .50, p %.3f)'%(auc,np.mean(np.array(nul)>=auc)))
