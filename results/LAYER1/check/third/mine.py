"""own worlds through an (otherwise unchanged) copy of layer2.   mine.py OUT LOTS KINDARM WORLD:STRENGTH:FIRSTSEED:HOWMANY ..."""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import layer2 as M, numpy as np; from multiprocessing import get_context
G=M.prepare(M.frame()); law,field=G['law'],G['field']; n=len(law); D=600
def world(w,a,seed):
    g=np.random.default_rng([99,int(seed)]); place=lambda p,q:g.normal(size=(p.max()+1,q))[p]
    base=lambda:g.normal(size=(D,D))/np.sqrt(D)*np.exp(-np.arange(D)/150)[:,None]; Mx=base(); Q=g.normal(size=(96,D))/np.sqrt(D); S=np.zeros((n,3,D),np.float32); Kk=np.unique(G['kinds'][0],return_inverse=True)[1][law]
    if w in('kmix','kmix0'):      # broad kind hidden as in 'hkinds' (.8) AND the law itself plain to all, spread exactly like the noise: nothing about laws to learn
        L=place(law,D)
        for s in range(3): v=.64*(s>0)*(w=='kmix'); S[:,s]=(.5*place(field,D)+g.normal(size=(n,D))+float(a)*(s>0)*L)@Mx+1.5*np.hstack([np.sqrt(v)*place(Kk,24)+np.sqrt(1-v)*g.normal(size=(n,24)),g.normal(size=(n,72))])@Q
    if w in('kclean','plain0'):    # as kmix, but the law spreads like ALL the rest, also over the 96 loud directions: apart from the kind there is nothing to learn, not even what to ignore. plain0: the same without the kind
        L=place(law,D); L2=place(law,96)
        for s in range(3): v=.64*(s>0)*(w=='kclean'); S[:,s]=(.5*place(field,D)+g.normal(size=(n,D))+float(a)*(s>0)*L)@Mx+1.5*(np.hstack([np.sqrt(v)*place(Kk,24)+np.sqrt(1-v)*g.normal(size=(n,24)),g.normal(size=(n,72))])+float(a)*(s>0)*L2)@Q
    if w=='meaning':   # 24 directions of meaning: law and the single thing (wordings of one thing share it); 72 as loud ones in which only the wording counts. General lesson: wording is noise. Rewordings of one thing teach it as well
        v=float(a)**2; thing=law*20+field
        for s in range(3): u=v*(s>0); S[:,s]=(.5*place(field,D)+g.normal(size=(n,D)))@Mx+1.5*np.hstack([(np.sqrt(u)*place(law,24)+np.sqrt(1-u)*place(thing,24))*.95+.3*g.normal(size=(n,24)),g.normal(size=(n,72))])@Q
    if w=='six':       # law plain to all, unevenly from law to law, at six kindred steps as in the real states; nothing to learn
        S=np.zeros((n,7,D),np.float32); st=np.exp(.5*g.normal(size=law.max()+1))[law][:,None]; L=place(law,D)*st; N0=.5*place(field,D)+g.normal(size=(n,D)); R=base()
        for s in range(7): S[:,s]=(.8*N0+.6*(.5*place(field,D)+g.normal(size=(n,D)))+float(a)*(0,.6,.8,.95,1,.9,.7)[s]*L)@(.8*Mx+.6*base())
    if w in('hidden','hkinds','hgroups','open'): return M.world(w,seed,a,G)
    return S
def job(j):
    w,a,s=j; H=dict(G); H['kindarm']=KA; H['S']=world(w,a,s); t=time.time(); return dict(world=w,strength=a,seed=s,**M.test(H,-1-LOTS,say=lambda *x:0,workers=1),sec=time.time()-t)
if __name__=='__main__':
    LOTS=int(sys.argv[2]); KA=int(sys.argv[3]); J=[(w,a,int(s)+i) for w,a,s,k in (x.split(':') for x in sys.argv[4:]) for i in range(int(k))]; R=[]; f=open(sys.argv[1]+'.txt','w')
    with get_context('fork').Pool(4) as P:
        for r in P.imap_unordered(job,J,chunksize=1):
            R.append(r); v1=r['pu']<=.05 and r['pd']<=.05 and r['gain']>M.MARGIN and (not LOTS or r['ps']<=1/(1+LOTS)+1e-9); print(r['world'],r['strength'],'seed',r['seed'],'V1',('YES' if v1 else 'no '),'LAW',('YES' if v1 and r['kind']<=.05 else 'no '),'trained %.3f untrained %.3f (five %.3f) gain %+.3f pu %.3f pd %.3f kind p %.3f'%(r['tr'],r['un'],r['un5'],r['gain'],r['pu'],r['pd'],r['kind']),'lots',('mean %.3f max %.3f'%(np.mean(r['lots']),max(r['lots'])) if LOTS else '-'),'| rivals',{k:round(v,3) for k,v in r['kindarms'].items()},'| in own kind',[{k[:9]:round(v,3) for k,v in x.items()} for x in r['gkind']],'same-kind maps there',[[round(z,3) for z in x] for x in (r['kvals'] or [])],'p trained over them',[[round(z,3) for z in x] for x in (r['kpairs'] or [])],'%.0fs'%r['sec'],file=f,flush=True)
    json.dump(R,open(sys.argv[1]+'.json','w'),default=float)
