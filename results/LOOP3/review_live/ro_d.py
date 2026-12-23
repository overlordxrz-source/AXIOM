"""reviewer's own replay of the random order (OWN10/11). ro.py FIELD ENGINE.gz OUT.npz DRAWS ARMSPEC"""
import sys, re, gzip, time, numpy as np, scipy.sparse as sp
Z=np.load('/Users/overlord/Projects/AXIOM/results/X18/record.npz'); S,Sp,D,Dp,fam,copy,mod=[Z[k] for k in ('S','Sp','D','Dp','fam','copy','mod')]
G=int(sys.argv[1]); eng=sys.argv[2]; outf=sys.argv[3]; DR=[int(x) for x in sys.argv[4].split(',')]; B=64
names=[l.rstrip('\n') for l in open('/private/tmp/claude-501/s/973041216138/scratchpad/loop3/names.txt')]
own=re.compile(r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal|Lean\.|Std\.\w*Package|\w+(\.\w+)*\.inst\w*Package)')
proofs={}; free=set()
for l in gzip.open(eng,'rt'):
    u=l.rstrip('\n').split('\t'); i,k,e=u[0].split(':'); i=int(i)
    if fam[i]!=G or u[1]!='1' or len(u)<6 or u[3]!='kernel' or any(x and not own.match(x) for x in u[5].split(',')): continue
    if k=='none': free.add(i); continue
    dd=D[Dp[i]:Dp[i+1]].tolist(); loc={names[j]:j for j in dd}; us={loc[x] for x in u[4].split(',') if x in loc}; proofs.setdefault(i,[]).append(tuple(sorted(us)) or tuple(sorted(set(dd))))
P=np.array(sorted(i for i in proofs if i not in free and not copy[i])); N=len(P); pr=[sorted(dict.fromkeys(proofs[i]),key=len) for i in P]; sc=(Dp[P+1]-Dp[P])>=2; top=P[-1]+1; f=mod[P]
A=sp.csr_matrix((np.ones(Sp[top]),S[:Sp[top]],Sp[:top+1]),shape=(top,S.max()+1)); AT=A.tocsc(); AT.sort_indices(); post=lambda x: AT.indices[AT.indptr[x]:AT.indptr[x+1]]
ln=np.diff(Sp)[:top].astype(float); csum=np.cumsum(ln); frz=np.zeros(top)
for j in range(top): frz[j]=np.sqrt(sum(np.log((j+1)/(np.searchsorted(post(x),j)+1))**2 for x in S[Sp[j]:Sp[j+1]]))+1e-9
def orders(i):
    acc=np.zeros(i)
    for x in S[Sp[i]:Sp[i+1]]: r=post(x); r=r[:np.searchsorted(r,i)]; acc[r]+=np.log((i+1)/(len(r)+1))**2
    m=csum[i-1]/i; o={}
    for k,v in (('cos',acc/(frz[:i]*frz[i])),('k1',acc/(1+ln[:i]/m)),('k.3',acc/(.3+ln[:i]/m))): z=np.argpartition(-v,min(2*B,i-1))[:2*B]; o[k]=z[np.argsort(-v[z],kind='stable')].tolist()
    return o
SO=[orders(int(i)) for i in P]
idf=np.log(top/np.maximum(np.diff(AT.indptr),1)); X=A[P]@sp.diags(idf); X=sp.csr_matrix(X); X=sp.diags(1/(np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel())+1e-9))@X; M=np.asarray((X@X.T).todense(),np.float32) if N<6000 else None; Xr=X.tocsr()
simrow=(lambda x: M[x]) if M is not None else (lambda x: np.asarray((Xr@Xr[x].T).todense()).ravel())
stem=np.array([re.sub(r'(_left|_right|_iff|_eq|_of_\w+|\'|_self|\d+)+$','',names[i].split('.')[-1]) for i in P])
def A_(use='L',S='cos',mem='own',win=None,bar=None,upto=None,mode='SSSL',src=None): return dict(src=src,use=use,S=S,mem=mem,win=win,bar=bar,upto=upto,mode=mode)
AR=eval('{'+sys.argv[5]+'}')
print(f'field {G}: closable {N} scored {sc.sum()} files {len(set(f.tolist()))}',flush=True)
def fill(SL,L,i):
    pos={}; a=b=t=0; lim=min(B,i)
    while len(pos)<lim and (a<len(SL) or b<len(L)):
        if t%4<3:
            while a<len(SL) and SL[a] in pos: a+=1
            if a<len(SL): pos[SL[a]]=len(pos)+1
        else:
            while b<len(L) and L[b] in pos: b+=1
            if b<len(L): pos[L[b]]=len(pos)+1
        t+=1
    return pos
import os,json; DUMP=os.environ.get('DUMP','').split(',') if os.environ.get('DUMP') else []; DB=[]
OUT={}; t0=time.time()
for dr in DR:
    st=np.random.default_rng([10,dr]).permutation(N); s=sc[st]; rk=np.cumsum(s)-1; n=s.sum(); c1,c2=n//3,2*n//3; third=np.empty(N,int); third[st]=np.where(rk<c1,0,np.where(rk<c2,1,2)); rng=np.random.default_rng([77,dr])
    K={a:[] for a in AR}; MP={a:{} for a in AR}; win={a:np.zeros(N,bool) for a in AR}; vis={a:np.zeros(N) for a in AR}; size={}
    for t,x in enumerate(st):
        i=int(P[x]); row=None
        if rk[t]>=c1 and not size: size={a:len(K[a]) for a in AR}
        row=simrow(x)
        for a,d in AR.items():
            L=[]
            sr=d['src'] or a
            if d['mem']!='none' and K[sr]:
                ids=np.array(K[sr]); ids=ids[ids!=x]
                if not len(ids): ids=np.array([],int)
                if d['win']=='latest' and size: ids=ids[-size[a]:]
                if d['win']=='rand' and size and len(ids)>size[a]: ids=rng.choice(ids,size[a],replace=False)
                b=d['bar']
                if b=='lib': ids=ids[P[ids]<i]
                elif b=='later': ids=ids[P[ids]>i]
                elif b=='file': ids=ids[f[ids]!=f[x]]
                elif b=='onlyfile': ids=ids[f[ids]==f[x]]
                elif b=='stem': ids=ids[stem[ids]!=stem[x]]
                elif isinstance(b,float): ids=ids[row[ids]<b]
                elif b=='lib+.8': ids=ids[(P[ids]<i)&(row[ids]<.8)]
                elif b=='file+lib': ids=ids[(P[ids]<i)&(f[ids]!=f[x])]
                vis[a][x]=len(ids)
                if len(ids):
                    c={}; last={}; ls={}
                    mp=MP[sr]
                    if d['use']=='L':
                        v=row[ids]; o=np.argsort(-v,kind='stable')[:100]
                        for y,w in zip(ids[o],v[o]):
                            if w>0:
                                for z in mp[int(y)][1]:
                                    if z<i: ls[z]=ls.get(z,0)+w
                    elif d['use']=='F':   # facts used in own proofs of the same file, by count
                        for y in ids[f[ids]==f[x]]:
                            for z in mp[int(y)][1]:
                                if z<i: ls[z]=ls.get(z,0)+1
                    elif d['use']=='nn1':   # only the single nearest remembered problems, in order
                        v=row[ids]; o=np.argsort(-v,kind='stable')[:20]
                        for r_,y in enumerate(ids[o]):
                            for z in mp[int(y)][1]:
                                if z<i: ls.setdefault(z,1e3-r_)
                    if d['use'] in 'C' or len(ls)<2*B:
                        cc=np.zeros(top)
                        for y in ids[-3000:]:
                            for z in mp[int(y)][1]: cc[z]+=1
                        nz=np.flatnonzero(cc[:i]); q=nz[np.argsort(-cc[nz],kind='stable')].tolist()
                    else: q=[]
                    L=[z for z,_ in sorted(ls.items(),key=lambda p:-p[1])]; seen=set(L); L=(L+[z for z in q if z not in seen])[:2*B]
            pos=fill(SO[x][d['S']],L,i); ok=[p for p in pr[x] if all(z in pos for z in p)]
            if ok: win[a][x]=True
            if a in DUMP and rk[t]>=c2 and sc[x]: DB.append((int(i),a,[int(z) for z in pos]))
            keep=pr[x][0] if d['mem']=='teacher' else ok[0] if ok and d['mem']=='own' else None
            if keep is not None and not(d['upto'] and rk[t]>=(c1 if d['upto']==1 else c2)): K[a].append(int(x)); MP[a][int(x)]=(t,keep)
    for a in AR: OUT[f'{dr}|{a}']=win[a]; OUT[f'v{dr}|{a}']=vis[a]
    OUT[f't{dr}']=third; print('draw',dr,round(time.time()-t0),'s; stored',{a:len(K[a]) for a in AR},flush=True)
np.savez_compressed(outf,P=P,sc=sc,f=f,arms=np.array(list(AR)),dr=np.array(DR),**OUT); print('seconds',round(time.time()-t0))
if DUMP: json.dump(DB,open(outf+'.json','w'))
