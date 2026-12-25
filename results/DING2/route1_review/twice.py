"""Reviewer: the rival 'ask twice' on all 16 networks, also when nobody says which rule holds: all 64 words of three letters from abcd are tried on n labelled examples, the first word that fits all is used.  python3 twice.py FILE..."""
import sys,itertools; sys.path.insert(0,'experiments/ding2'); from route import *
W=[''.join(p) for p in itertools.product('abcd',repeat=3)]
for f in sys.argv[1:]:
    w=torch.load(f); g=torch.Generator().manual_seed(91); q=torch.randint(N,(4000,4),generator=g); r=[]
    def ask(u,v,x=0): e=torch.full((len(u),4),N); e[:,x]=u; e[:,x+1]=v; return linear(states(w,e)[3],w[5]).argmax(1)
    with torch.no_grad(): A={s:ask(q[:,'abcd'.index(s[0])],ask(q[:,'abcd'.index(s[1])],q[:,'abcd'.index(s[2])])) for s in W}
    for t in('dab','dbc','dac'):
        y=word(q,t); need=[]
        for i in range(200):   # 200 separate draws: how many examples until only the true word fits
            z=q[i*10:i*10+10]; yy=y[i*10:i*10+10]; n=next((n for n in range(1,11) if all(s==t or not bool((A[s][i*10:i*10+n]==yy[:n]).all()) for s in W)),None); need.append(n or 99)
        r.append('%s right %.4f examples until only the true word fits: mean %.2f most %d'%(t,(A[t]==y).float().mean().item(),sum(need)/200,max(need)))
    print(f.split('/')[-1][:-3],'|',' | '.join(r),flush=True)
