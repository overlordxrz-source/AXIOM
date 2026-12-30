"""Verdict of every problem under other settings, and how close the outcome is to its thresholds."""
import numpy as np; from mine import *
Z=np.load('results/SWITCH2/data2.npz'); P=[p for p in dict.fromkeys(k.split('|')[0] for k in Z.files) if p!='first repeat']
rg=lambda a:[(0,a)]+[(a,.1)]+R[2:]
V={'registered':{}, 'hair 0':dict(hair=0),'hair 5':dict(hair=5),'hair 20':dict(hair=20),'inner .0125':dict(rings=rg(.0125)),'inner .05':dict(rings=rg(.05)),'outer .2-.4':dict(rings=R[:4]),'outer .8-1.6':dict(rings=R+[(.8,1.6)]),'slices 4':dict(k=4),'slices 16':dict(k=16),'slices 40':dict(k=40)}
def outcome(res):
    use={p:v for p,v in res.items() if not any(x.startswith(('ONE','TOO')) for x in v)}; b=sum(v==['BALANCE']*2 for v in use.values()); s=sum(v==['SWITCH']*2 for v in use.values()); n=len(use)
    return f'usable {n} BAL {b} SW {s}: '+('too few' if n<5 else 'switch' if s>n/2 else 'balance usual' if b>n/2 else 'neither')
D={(p,w):load(Z,p,w) for p in P for w in(0,1)}; short={'BALANCE':'BAL','UNCLEAR':'UNC','NOT SEEN':'NOT','TOO FEW':'few','SWITCH':'SWITCH','BORDER':'BORDER'}
def line(t,**a):
    cut=a.pop('cutf',None); res={}
    for p in P:
        res[p]=[]
        for w in(0,1): X,c,f,h,nm,fl=D[p,w]; res[p].append(judge(X,c,f,h,nm,B=400,cut=None if cut is None else cut(c,fl,h),**a)['v'])
    print(f'{t:<16}',' | '.join(p[:9]+' '+'/'.join('ONE' if v.startswith('ONE') else short[v] for v in res[p]) for p in P),'||',outcome(res),flush=True)
for t,a in V.items(): line(t,**a)
for q in('code','text','binary'): line('only '+q,cutf=lambda c,fl,h:fl==q)
line('dear half',cutf=lambda c,fl,h:c.sum(1)>np.median(c.sum(1))); line('dear quarter',cutf=lambda c,fl,h:c.sum(1)>np.quantile(c.sum(1),.75))
print('halves swapped'); 
res={p:[] for p in P}
for p in P:
    for w in(0,1): X,c,f,h,nm,fl=D[p,w]; o=judge(X,c,f,~h,nm); res[p].append(o['v']); show('  swapped '+p+' '+'AB'[w],o)
print(outcome(res))
print('side (limit .70), 95% by files, and share of inner-ring cases removed by the 10-step rule; sign of A = sign of B inside')
rng=np.random.default_rng(3)
for p in P:
    for w in(0,1):
        X,c,f,h,nm,fl=D[p,w]; t=~h; d=np.log2(np.maximum(c[t,1],1e-9)/np.maximum(c[t,0],1e-9)); g=abs(c[t,0]-c[t,1]); m=(abs(d)<=.4)&(g>10); u,fi=np.unique(f[t],return_inverse=True); W=rng.multinomial(len(u),np.ones(len(u))/len(u),2000); a=W@np.bincount(fi[m&(d>0)],minlength=len(u)); b=W@np.bincount(fi[m],minlength=len(u)); s=np.maximum(a/b,1-a/b)
        i=(abs(d)<=.025)&(g>0); o=D[p,1-w][1][t]; do=np.sign(o[:,1]-o[:,0]); j=i&(g>10)
        print(f'  {p:<20}{"AB"[w]} side {max((d[m]>0).mean(),(d[m]<0).mean()):.4f} [{np.quantile(s,.025):.3f},{np.quantile(s,.975):.3f}] P(side>.7) {(s>.7).mean():.2f}  removed {(i&(g<=10)).sum()/i.sum():.2f} of {i.sum()}, exact ties {(g==0).sum()}; other count same sign {(do==np.sign(d))[j].mean():.2f}; |D| of the kept inner ones: 10% {np.quantile(abs(d[j]),.1):.4f}')
