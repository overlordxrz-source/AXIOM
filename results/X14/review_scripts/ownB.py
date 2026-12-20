import sys,itertools; sys.path.insert(0,sys.argv[1]); from own import *
sys.path.insert(0,'experiments/x14'); from x14 import Named
H=[(p,s) for p in itertools.permutations(range(3)) for s in itertools.product((1,-1),repeat=3)]
def setup(s):
    o=np.random.default_rng([s,1403]).permutation(16); g=[[NAMES[i] for i in o[4*q:4*q+4]] for q in range(4)]; N={k:KINDS[k](np.random.default_rng([s,1407,i])) for i,k in enumerate(NAMES)}
    r=np.random.default_rng([s,1402]); c=[(1,2,0),(2,0,1)]; i=r.integers(2); s1,s2=r.choice([-1,1],3),r.choice([-1,1],3); return g,N,[(c[i],s1),(c[1-i],s2)]
def main():
    Z={}; cut={}
    for s in range(6):
        g,N,Tw=setup(s); nets={m:load(f'results/X14/net/{s}_{m}.pt',Named) for m in('chain1','chain2','mid1','mid2','cut','direct1')}; nets['WRONG SEED']=load(f'results/X14/net/{(s+1)%6}_chain1.pt',Named)
        for la,lb in((0,3),(0,2),(1,3),(1,2),(0,1),(2,3)):
            for p in range(4):
                for q in range(4):
                    r=np.random.default_rng([556,s,la,lb,p,q]); ka,kb=g[la][p],g[lb][q]; I,J=Sur(N[ka],r),Sur(N[kb],r); x=pop(r,64); zi=I(x); P={'t1':J(tw(x,*Tw[0])),'t2':J(tw(x,*Tw[1])),'nat':J(x)}; sym48=(la,lb)==(0,3)
                    if sym48: P48=[J(tw(x,*h)) for h in H]
                    for m,net in nets.items():
                        a=phi(net,zi,I.U,NAMES.index(ka))
                        for t,v in P.items(): Z.setdefault((m,(la,lb),t),np.zeros((6,4,4)))[s,p,q]=rank(a,phi(net,v,J.U,NAMES.index(kb))).mean()
                        if sym48 and m in('cut','mid1','chain1'):
                            b=phi(net,np.concatenate(P48),J.U,NAMES.index(kb)).reshape(48,64,-1); cut.setdefault((m,s),np.zeros((48,16)))[:,4*p+q]=[rank(a,b[h]).mean() for h in range(48)]
        for m in('cut','mid1','chain1'):
            v=cut[m,s].mean(1); o=np.argsort(-v)[:3]; per=cut[m,s].argmax(0); print(s,m,'best of 48:',[(H[h],round(v[h],1)) for h in o],'twists',[(t[0],tuple(int(z) for z in t[1])) for t in Tw],'couples agreeing on the best:',(per==o[0]).sum(),'/16',flush=True)
    M=lambda m,L,t:Z[m,L,t].mean((1,2))
    for L in((1,2),(0,2),(1,3),(0,3),(0,1),(2,3)):
        print('link',L); 
        for m in('chain1','chain2','mid1','mid2','cut','direct1','WRONG SEED'): print(f'   {m:10s}',{t:round(M(m,L,t).mean(),1) for t in('t1','t2','nat')})
        for c in('chain','mid'): print('   own-other',c,ci(.5*(M(c+'1',L,'t1')-M(c+'1',L,'t2')+M(c+'2',L,'t2')-M(c+'2',L,'t1'))))
if __name__=='__main__': main()
