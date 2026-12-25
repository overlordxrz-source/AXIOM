from lib import *; import lib; t0=time.time(); base=lib.dev
def dev2(kind,s,z):
    if kind=='rho9 all leads':                      # agent 1: random and false move with the others
        d=np.zeros(z.shape[:-1]+(8,)); d[...,1:]=s*(.9**.5*z[...,[8]]+.1**.5*z[...,1:8]); return d
    if kind=='rho9 text only':                      # agent 2: only far, package, unpaired, dictionary, near move together
        d=z[...,:8]*s*.05**.5; d[...,3:]+=s*.9**.5*z[...,[8]]; return d
    return base(kind,s,z)
lib.dev=dev2
print('## side tables, 8 per kind, 4 answers: C, E, F')
for w,n in((W1,'world 1'),(W2,'world 2')):
    for k in('rho9 all leads','rho9 text only'): print(n,k,[need(c,8,4,w,kind=k) for c in 'CEF'],f'[{time.time()-t0:.0f}s]',flush=True)
print('## kindest corner, 1 per kind, 4 answers, case C'); 
for D,T in((.8,0.),(.85,0.),(.8,.05),(.85,.05)): print('D',D,'T',T,need('C',1,4,dict(D=D,T=T,su=0.),s=.05),need('C',1,4,dict(D=D,T=T,su=.1),s=.05))
print('## old program itself at finer sizes: useless stopped (its need() knows only 400, 450, 500), and lead 5')
src=open('old_t1_size.py').read().split("print('check at")[0]; ns={}; exec(src,ns)
for seed in(1,2,3):
    ns['rng']=np.random.default_rng(seed); a=ns['kinds'](1,0,.10,'same',tries=4); b=ns['kinds'](1,.05,.10,'same',tries=4); mu=b[0].copy(); mu[[0,5,6]]=.50; mu[1:4]=.45
    print('seed',seed,'stop at 380/400/420/450',[round(float(ns['run'](*a,K)[1]),3) for K in(380,400,420,450)],'| lead 5, pass at 600/650/700: as run',[round(float(ns['run'](*b,K)[0]),3) for K in(600,650,700)],'with the lead exactly 5',[round(float(ns['run'](mu,b[1],K)[0]),3) for K in(600,650,700)],f'[{time.time()-t0:.0f}s]',flush=True)
