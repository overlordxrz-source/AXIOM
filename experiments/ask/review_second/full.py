# whole collection of 329 files, as the user of 'file' meets it: does cutting ONE family's computed places change the answer? files: all hit files + up to 25 per family capped
import sys,runpy,os,collections,time
part=int(sys.argv[1]); parts=int(sys.argv[2])
sys.argv=['b2.py','small.lst','0','999','soft']; g=runpy.run_path('b2.py'); strip,D=g['strip'],g['D']
import subprocess
T=os.getcwd()+'/m_full'; os.makedirs(T,exist_ok=True)
files=sorted(os.listdir(D)); S={f:strip(f) for f in files}; fam=[f for f in files if S[f][0]]
cand={}
for f in fam:
    c=[]
    for q in ('m_soft/'+f+'.hits','tg/m_soft/'+f+'.hits','m_soft/'+f+'.xhits'):
        if os.path.exists(q): c+=[p for p in open(q).read().split('\n') if p][:40]
    cand[f]=sorted(set(c))[:60]
def ask(text,name,P,opt):
    q=T+'/'+name; open(q,'w',encoding='latin1').write(text); open(q+'.l','w').write('\n'.join(P)+'\n')
    r=subprocess.run(['/usr/bin/file',*opt,'-N','-0','-0','-f',q+'.l'],capture_output=True,env={'MAGIC':q}); s=r.stdout.split(b'\0'); return dict(zip(s[0::2],s[1::2])),r.stderr.count(b'\n')
allt=''.join(S[f][1] for f in files)
for i,f in enumerate(fam):
    if i%parts!=part or not cand[f]: continue
    cut=''.join(S[h][2] if h==f else S[h][1] for h in files); out=[]
    for opt in ([],['-k']):
        x,e=ask(allt,f'{part}.a',cand[f],opt); y,e2=ask(cut,f'{part}.b',cand[f],opt)
        out.append(sum(x.get(p.encode())!=y.get(p.encode()) for p in cand[f]))
    print('W',f,'files',len(cand[f]),'changes: first answer',out[0],'all answers',out[1],'warn',e,e2,flush=True)
